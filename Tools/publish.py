from lxml import etree
from pathlib import Path
from rdflib import Graph
from os import path
from datetime import datetime
from html import escape
import re
import sys

from publish_resources import publish_resource_dataset
from site_templates import (
    redirect_html_template,
    table_row_html_template,
    concept_table_row_html_template,
    collection_table_row_html_template,
    concept_scheme_page,
    collection_page,
    frontpage,
    COPY_ICON,
)

publication_base_path = r"../docs"

def publish_item(data, name, relative_path="", base_path=None):
    if base_path is None:
        base_path = publication_base_path

    # Define all folder and path names
    item_path = Path(base_path).joinpath(Path(relative_path)).joinpath(Path(name))
    print(f"Publishing {item_path}")

    item_file_name = Path(name)

    item_file_path = item_path.parent.joinpath(item_file_name)
    item_index_path = item_path.joinpath(Path("index.html"))

    # Create path
    item_path.mkdir(parents=True, exist_ok=True)

    # Write index.html
    item_index_path.write_text(
      redirect_html_template.format(identifier=name),
      encoding="utf-8"
    )

    # Write .rdf data
    Path(f"{item_file_path}.rdf").write_bytes(
        etree.tostring(data, pretty_print=True)
    )

    # Generate .jsonld data based on .rdf
    convert_rdfxml_to_jsonld(
        f"{item_file_path}.rdf",
        f"{item_file_path}.jsonld"
    )

    # Generate .ttl data based on .rdf
    convert_rdfxml_to_turtle(
        f"{item_file_path}.rdf",
        f"{item_file_path}.ttl"
    )

def clean_directory(path: str, excluded_files: set):
    path = Path(path)
    folders_to_delete = []
    for item in path.iterdir():
        if item.is_dir():
            folders_to_delete.append(item)
            clean_directory(item, excluded_files)
        elif item.is_file() and item.name not in excluded_files:
            item.unlink()
    for folder in  folders_to_delete:
        if not any(folder.iterdir()):
            folder.rmdir()

def convert_rdfxml_to_jsonld(source_path, destination_path):
    # Parse to graph
    graph = Graph()
    graph.parse(source_path, format='application/rdf+xml')

    # Extend context
    context = {f"@{key}": value for key, value in etree.parse(str(source_path)).getroot().nsmap.items()}
    #context["@language"] = "en"

    # Serialize rdflib graph to JSON-LD
    data = graph.serialize(format='json-ld', indent=4, context=context, sort_keys=False, use_native_types=True)

    # Write JSON-LD data to a file
    Path(destination_path).write_text(data, encoding="utf-8")

def convert_rdfxml_to_turtle(source_path, destination_path):
    # Parse to graph
    graph = Graph()
    graph.parse(source_path, format='application/rdf+xml')

    # Serialize rdflib graph to JSON-LD
    data = graph.serialize(format='turtle')

    # Write JSON-LD data to a file
    Path(destination_path).write_text(data, encoding="utf-8")




def format_date(value):
    """Return (YYYY-MM-DD, '4 Jun 2026') from an ISO-ish timestamp; empty strings if unparsable."""
    if not value:
        return "", ""
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return value[:10], value[:10]
    return parsed.date().isoformat(), f"{parsed.day} {parsed:%b %Y}"


def scheme_kind(label):
    if label.startswith("Standard") and label.endswith("TypeList"):
        return "codelist", "ENTSO-E codelist"
    return "reference", "Reference data"


def namespace_of(url):
    base = url.split("#")[0].rstrip("/")
    if "cim4.eu/ns/nc" in base:
        return "nc"
    if "iec.ch/TC57" in base or "cim.ucaiug.io" in base:
        return "cim"
    if "entsoe" in base:
        return "eu"
    return base.split("/")[-1] or base


def version_key(version):
    """'5.10.0' > '5.9.1': compare version numbers part by part."""
    return tuple(int(p) if p.isdigit() else 0 for p in re.split(r"[.\-_]", version or "0"))


def escaped(metadata):
    return {key: escape(value) if isinstance(value, str) else value for key, value in metadata.items()}

def get_dataset_metadata(data):
    dataset = data.find("{*}ConceptScheme")

    if dataset is None:
        dataset = data.find("{*}Dataset")

    if dataset is None:
        raise ValueError("No ConceptScheme or Dataset found.")

    metadata = {
        child.tag.split("}")[1]: child.text
        for child in dataset.getchildren()
        if child.text is not None
    }

    if "prefLabel" not in metadata and "title" in metadata:
        metadata["prefLabel"] = metadata["title"]

    if "definition" not in metadata and "description" in metadata:
        metadata["definition"] = metadata["description"]

    if "modified" not in metadata and "issued" in metadata:
        metadata["modified"] = metadata["issued"]

    if not metadata.get("version"):
        metadata["version"] = "1"

    return dataset, metadata

def main(html_only=False):
  data_to_publish = [
    "../GeneratedData/PowerFlowSettings.rdf",
    "../GeneratedData/BaseVoltage.rdf",
    "../GeneratedData/entsoe-codelist-StandardEicTypeList.rdf",
    "../GeneratedData/entsoe-codelist-StandardMarketProductTypeList.rdf",
    "../GeneratedData/entsoe-codelist-StandardReasonCodeTypeList.rdf",
    "../GeneratedData/entsoe-codelist-StandardRoleTypeList.rdf",
    "../GeneratedData/entsoe-codelist-StandardStatusTypeList.rdf",
    "../GeneratedData/Confidentiality.rdf",
    "../GeneratedData/FaultCauseType.rdf",
    "../GeneratedData/PropertyReference.rdf",
    "../GeneratedData/allocated-eic.rdf"
]

  files_to_keep = {
    "CNAME",
    "github-mark-white.svg",
    ".nojekyll"
  }

  # TODO - add a conf file for data to be published
  # TODO - add status to ConceptScheme and Concept so that official and unofficial lists can be differentiated

  # Clean (skipped with --html-only, which only re-renders the HTML pages)
  if not html_only:
    clean_directory(publication_base_path, files_to_keep)

  # Generate new content
  frontpage_rows = ""
  total_concepts = 0
  main_identifiers = set()

  for item in data_to_publish:
    # Parse XML and find relevant elements
    parser = etree.XMLParser(remove_blank_text=True, huge_tree=True)
    data = etree.parse(item, parser=parser)

    concept_scheme, concept_scheme_metadata = get_dataset_metadata(data)
    concepts = list(data.iterfind("{*}Concept"))
    collection = data.find("{*}Collection")
    members = collection.findall("{*}hadMember") if collection is not None and not concepts else []

    publication_name = (
        "PropertyReference"
        if Path(item).name == "PropertyReference.rdf"
        else concept_scheme_metadata["prefLabel"]
    )

    for key in ("definition", "modified", "identifier"):
      if not concept_scheme_metadata.get(key):
        concept_scheme_metadata[key] = ""

    # Presentation-only fields for the HTML pages
    count = len(concepts) if concepts else len(members)
    total_concepts += count
    modified_date, modified_display = format_date(concept_scheme_metadata["modified"])
    kind, kind_label = scheme_kind(concept_scheme_metadata["prefLabel"])
    page_metadata = escaped(concept_scheme_metadata)
    page_metadata.update(
      path=publication_name,
      kind=kind,
      kind_label=kind_label,
      concept_count=f"{count:,}",
      concept_unit="properties" if members else ("concept" if count == 1 else "concepts"),
      modified_date=modified_date,
      modified_display=modified_display or "&mdash;",
      copy_icon=COPY_ICON,
    )

    frontpage_rows += table_row_html_template.format(**page_metadata)
    main_identifiers.add(concept_scheme_metadata["identifier"])

    # Publish ConceptScheme
    if not html_only:
      publish_item(
        data,
        publication_name
      )

    # Publish Concepts
    concept_rows = []
    relative_path = publication_name

    if members:
      member_rows = []

      for member in members:
        member_url = member.attrib.get(
          "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}resource",
          ""
      )

        if not member_url:
          continue

        member_label = member_url.split("#")[-1].split("/")[-1]

        member_rows.append(collection_table_row_html_template.format(
          url=escape(member_url),
          label=escape(member_label),
          namespace=escape(namespace_of(member_url))
        ))

      print(f"Generating collection index for {publication_base_path}/{relative_path}")

      index_dir = Path(publication_base_path).joinpath(relative_path)
      index_dir.mkdir(parents=True, exist_ok=True)
      index_dir.joinpath("index.html").write_text(
          collection_page(page_metadata, "".join(member_rows)),
          encoding="utf-8"
      )

    for concept in concepts:
        name = concept.attrib.values()[0].split("/")[-1]

        # Extract concept metadata
        concept_metadata = {child.tag.split("}")[1]: child.text for child in concept.getchildren() if child.text != None}

        concept_metadata["url"] = concept.attrib.values()[0]

        if not html_only:
          # Wrap concept in RDF root element
          rdf_root = etree.Element('{http://www.w3.org/1999/02/22-rdf-syntax-ns#}RDF', nsmap=concept.nsmap)
          rdf_root.append(concept)

          publish_item(rdf_root, name, relative_path)

        if len(concept_metadata.values()) == 0:
            print(f"ERROR - empty concept {concept.attrib}")
            continue

        if not concept_metadata.get("definition"):
            print(f"WARNING - Concept missing definition {concept_metadata}")
            concept_metadata["definition"] = ""

        if not concept_metadata.get("prefLabel"):
            print(f"WARNING - Concept missing prefLabel {concept_metadata}")
            concept_metadata["prefLabel"] = ""

        if not concept_metadata.get("identifier"):
            print(f"WARNING - Concept missing identifier {concept_metadata}")
            concept_metadata["identifier"] = ""

        concept_rows.append(concept_table_row_html_template.format(**escaped(concept_metadata)))

    # Publish Concept Index
    if concepts:
      print(f"Generating index for {publication_base_path}/{relative_path}")
      index_dir = Path(publication_base_path).joinpath(relative_path)
      index_dir.mkdir(parents=True, exist_ok=True)
      index_dir.joinpath("index.html").write_text(
          concept_scheme_page(page_metadata, "".join(concept_rows)),
          encoding="utf-8"
      )

  # General reference datasets (activities, licenses, profiles, test data, ...),
  # moved here from ReliCapGrid so that ERD is their master.
  resource_files = sorted(Path("../ReferenceData").glob("*/*.xml"))
  resource_cards = []
  for source in resource_files:
    # Always published in full: these datasets are small, so --html-only
    # still produces their per-resource files.
    resource_cards.append(publish_resource_dataset(
        source, publish_item, publication_base_path, format_date, html_only=False
    ))

  # Several versions of one dataset (same dcat:isVersionOf): only the newest
  # is current, the others are labelled as archived versions.
  newest = {}
  for meta, _ in resource_cards:
    if meta["is_version_of"]:
      key = meta["is_version_of"]
      if key not in newest or version_key(meta["raw_version"]) > version_key(newest[key]):
        newest[key] = meta["raw_version"]

  shown_resource_cards = 0
  for meta, count in resource_cards:
    # Already on the front page as a main scheme (e.g. the current PropertyReference).
    if meta["raw_identifier"] and meta["raw_identifier"] in main_identifiers:
      continue
    if meta["is_version_of"] and meta["raw_version"] != newest[meta["is_version_of"]]:
      meta["kind_label"] = "Archived version"
    total_concepts += count
    shown_resource_cards += 1
    frontpage_rows += table_row_html_template.format(**meta)

  print(f"Generating frontpage to {publication_base_path}")
  Path(publication_base_path).joinpath(
      "index.html"
  ).write_text(
      frontpage(frontpage_rows, len(data_to_publish) + shown_resource_cards, f"{total_concepts:,}"),
      encoding="utf-8"
  )
  print("Done")

if __name__ == "__main__":
  # python publish.py --html-only  ->  re-render the HTML pages without touching the data files
  main(html_only="--html-only" in sys.argv)
