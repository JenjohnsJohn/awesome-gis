# awesome-gis

**Developer preview · MIT**

## Purpose

Calculate a small great-circle distance and validate coordinate bounds. This compact, original exercise turns the curated reading list into a reproducible decision or invariant.

## Official reading path

- [RFC 7946 GeoJSON](https://www.rfc-editor.org/rfc/rfc7946)
- [OGC Simple Features overview](https://www.ogc.org/standard/sfa/)

## Reproduce

Prerequisites: Python 3.12 or later.

Run:

```sh
python -m unittest -v
```

The tests use small synthetic inputs, require no credentials, and make no network calls.

## Example

Run the commands above to verify the documented invariant. Change one synthetic input, rerun the checks, and compare the resulting decision without modifying source links.

## Limitations

This spherical approximation is for learning only. It does not handle ellipsoidal geodesics, altitude, projections, antimeridian geometry, routing or surveying.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

