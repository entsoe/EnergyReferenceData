# Reference data (non-SKOS)

General reference datasets published on energy.referencedata.eu: activities,
licenses, confidentiality levels, conformance releases and profiles,
PropertyReference, and the ReliCapGrid test parties, frames and models.

**This folder is the master copy.** The files were moved here from
[ReliCapGrid](https://github.com/entsoe/ReliCapGrid) `Instance/referenceData/NetworkCode/cimxml`
(commit cf8e57b, 4 Dec 2026). Change them here, not in ReliCapGrid.

- `NCP/` - one RDF/XML file per dataset, unchanged from ReliCapGrid.
- Test data (ReliCapGrid's fictional parties, frames and models) lives under
  `https://energy.referencedata.eu/test/` and is labelled "ReliCapGrid test data" on the site.

`Tools/publish.py` publishes every resource in these files at the address in
its `rdf:about` (for example `https://energy.referencedata.eu/activity/SR-AE`),
as RDF/XML, JSON-LD and Turtle, plus a listing page per dataset. Resources
whose address has a `#fragment` are published inside the document before the `#`.
