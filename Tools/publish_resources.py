"""Publish general RDF reference datasets (activities, licenses, profiles,
test parties/frames/models, ...) so that every resource gets a working
address on energy.referencedata.eu.

Unlike the SKOS concept schemes handled in publish.py, these files contain
any kind of resource (prov:Activity, dcterms:LicenseDocument, prof:Profile,
dcat:Dataset, ...). Each resource is published at the path of its own URI:

    https://energy.referencedata.eu/activity/SR-AE
      -> docs/activity/SR-AE.rdf / .jsonld / .ttl  (+ redirect page)

Resources whose URI has a #fragment are published inside the document
before the '#'. The whole file is published at the dataset's own URI,
together with a human-readable listing page.
"""

from collections import OrderedDict
from html import escape
from pathlib import Path

from lxml import etree

from site_templates import (
    COPY_ICON,
    concept_scheme_page,
    resource_table_row_html_template,
    resource_table_row_external_html_template,
)

DOMAIN = "https://energy.referencedata.eu/"
RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"

# Properties tried, in order, for a resource's display label / description.
LABEL_KEYS = ("prefLabel", "title", "name", "label", "IdentifiedObject.name", "identifier")
DESCRIPTION_KEYS = ("definition", "description", "comment", "IdentifiedObject.description")


def _local(tag):
    return tag.split("}")[-1] if isinstance(tag, str) else ""


def _uri(node):
    about = node.get(f"{RDF}about")
    return about.replace("http://energy.referencedata.eu/", DOMAIN) if about else None


def _first_text(node, keys):
    by_key = {}
    for child in node:
        key = _local(child.tag)
        text = (child.text or "").strip()
        if text and key not in by_key:
            by_key[key] = text
    for key in keys:
        for candidate, text in by_key.items():
            if candidate == key or candidate.endswith("." + key):
                return text
    return ""


def _local_refs(node):
    """IDs of document-local nodes (rdf:ID / rdf:nodeID) a node refers to."""
    refs = set()
    for el in node.iter():
        resource = el.get(f"{RDF}resource", "")
        if resource.startswith("#"):
            refs.add(resource[1:])
        if el.get(f"{RDF}nodeID"):
            refs.add(el.get(f"{RDF}nodeID"))
    return refs


def _header(root):
    """The node describing the file itself: dcat:Dataset, else skos:ConceptScheme."""
    for wanted in ("Dataset", "ConceptScheme"):
        for node in root:
            if _local(node.tag) == wanted and (_uri(node) or "").startswith(DOMAIN):
                return node
    return None


def _kind(path):
    if "ReliCapGrid" in path or path.startswith("test/"):
        return "test", "ReliCapGrid test data"
    return "reference", "NCP reference data"


def publish_resource_dataset(source, publish_item, publication_base_path,
                             format_date, html_only=False):
    """Publish one file. Returns (frontpage card metadata, number of resources)."""
    parser = etree.XMLParser(remove_blank_text=True, huge_tree=True)
    tree = etree.parse(str(source), parser=parser)
    root = tree.getroot()
    nsmap = root.nsmap

    header = _header(root)
    if header is None:
        raise ValueError(f"{source}: no dcat:Dataset or skos:ConceptScheme with an energy.referencedata.eu URI")
    dataset_uri = _uri(header).split("#")[0]
    dataset_path = dataset_uri[len(DOMAIN):].strip("/")

    local_nodes = {}
    for node in root:
        node_id = node.get(f"{RDF}ID") or node.get(f"{RDF}nodeID")
        if node_id:
            local_nodes[node_id] = node

    # Group resources by the document they belong to (URI before '#').
    documents = OrderedDict()
    external = []
    for node in root:
        uri = _uri(node)
        if not uri:
            continue
        if uri.startswith(DOMAIN):
            documents.setdefault(uri.split("#")[0], []).append(node)
        else:
            external.append(node)

    rows = []
    for doc_uri, nodes in documents.items():
        for node in nodes:
            if node is header:
                continue
            label = _first_text(node, LABEL_KEYS) or _uri(node).rstrip("/").split("/")[-1]
            rows.append(resource_table_row_html_template.format(
                url=escape(doc_uri),
                prefLabel=escape(label),
                type=escape(_local(node.tag)),
                definition=escape(_first_text(node, DESCRIPTION_KEYS)),
                identifier=escape(_uri(node)),
            ))

        if html_only or doc_uri.rstrip("/") == dataset_uri.rstrip("/"):
            continue

        # One document per URI: the resources plus the local nodes they use.
        document = etree.Element(f"{RDF}RDF", nsmap=nsmap)
        included = set()
        queue = list(nodes)
        while queue:
            current = queue.pop(0)
            document.append(_copy(current))
            for ref in _local_refs(current):
                if ref in local_nodes and ref not in included:
                    included.add(ref)
                    queue.append(local_nodes[ref])
        path = Path(doc_uri[len(DOMAIN):].strip("/"))
        publish_item(document, path.name, str(path.parent) if str(path.parent) != "." else "")

    # Resources defined elsewhere (e.g. ap.cim4.eu profiles) are listed and
    # linked, but published only as part of the whole file.
    for node in external:
        uri = _uri(node)
        rows.append(external_row(
            uri, _first_text(node, LABEL_KEYS) or uri.rstrip("/").split("/")[-1],
            _local(node.tag), _first_text(node, DESCRIPTION_KEYS)))

    # Collection members (e.g. PropertyReference) point at external terms.
    for node in root:
        for child in node:
            if _local(child.tag) == "hadMember":
                member = child.get(f"{RDF}resource", "")
                if member and not member.startswith(DOMAIN):
                    rows.append(external_row(
                        member, member.split("#")[-1].split("/")[-1], "member", ""))

    if not html_only:
        # The whole file, at the dataset's own address.
        whole = Path(dataset_path)
        publish_item(root, whole.name, str(whole.parent) if str(whole.parent) != "." else "")

    count = len(rows)
    label = _first_text(header, ("title", "prefLabel", "label")) or Path(source).stem
    modified_date, modified_display = format_date(_first_text(header, ("modified", "issued")))
    kind, kind_label = _kind(dataset_path)
    depth = len(Path(dataset_path).parts)
    meta = {
        "prefLabel": escape(label),
        "definition": escape(_first_text(header, DESCRIPTION_KEYS)),
        "version": escape(_first_text(header, ("version", "versionInfo")) or "1"),
        "modified": escape(_first_text(header, ("modified", "issued"))),
        "modified_date": modified_date,
        "modified_display": modified_display or "&mdash;",
        "identifier": escape(_first_text(header, ("identifier",)) or dataset_uri),
        "path": dataset_path,
        "root": "../" * depth,
        "kind": kind,
        "kind_label": kind_label,
        "concept_count": f"{count:,}",
        "concept_unit": "resource" if count == 1 else "resources",
        "copy_icon": COPY_ICON,
        "source": Path(source).name,
        # Used by publish.py to spot older versions and duplicates of main schemes.
        "is_version_of": _resource_of(header, "isVersionOf"),
        "raw_identifier": _first_text(header, ("identifier",)),
        "raw_version": _first_text(header, ("version", "versionInfo")),
    }

    # Human-readable listing page at the dataset's address. Written after
    # publish_item, which would otherwise put a redirect page here.
    page_dir = Path(publication_base_path).joinpath(dataset_path)
    page_dir.mkdir(parents=True, exist_ok=True)
    page_dir.joinpath("index.html").write_text(
        concept_scheme_page(meta, "".join(rows)), encoding="utf-8"
    )
    print(f"Published {source} -> {dataset_path} ({count} resources)")
    return meta, count


def external_row(uri, label, kind, description):
    return resource_table_row_external_html_template.format(
        url=escape(uri), prefLabel=escape(label), type=escape(kind),
        definition=escape(description), identifier=escape(uri))


def _resource_of(node, key):
    for child in node:
        if _local(child.tag) == key:
            return child.get(f"{RDF}resource", "")
    return ""


def _copy(node):
    return etree.fromstring(etree.tostring(node))
