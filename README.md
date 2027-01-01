[English](README.md) · [فارسی](README.fa.md)

# Quantum Entanglement — Bell & EPR

![Original conceptual illustration: photon polarization and entangled-pair analyzers](docs/media/cover.svg)

**Hossein Karbalaei Hadi** · Electrical engineering · Interactive scientific education

A Persian-first, standalone HTML presentation with 50 slides on the EPR paradox, spin, photon polarization, Bell inequalities, CHSH and the history of experimental tests. It preserves the educational narrative and browser runtime of the approved presentation while using original schematic artwork, synthetic scene textures and links to the primary research instead of reproducing third-party documents or images.

## Run offline

Latest published edition: **v0.1.0** · [Release notes](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/tag/v0.1.0)

| Download | Use |
|---|---|
| [Offline ZIP](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/quantum-bell-epr-v0.1.0-offline.zip) | Extract and open the HTML in Chrome or Edge. |
| [Standalone HTML](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/EPR-Public.html) | Open directly in a modern browser. |
| [Source ZIP](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/quantum-bell-epr-v0.1.0-source.zip) | Reproducible HTML snapshot, build and numerical checks. |
| [SHA-256 checksums](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases/download/v0.1.0/SHA256SUMS.txt) | Verify the integrity of downloaded files. |

Space/arrow keys navigate; WebGL is recommended. External research links require internet access.

The public edition differs from the private university master: no journal scans, full article translations, photographs, externally sourced research figures or real map tiles are bundled. All city geometry is schematic, and visuals are educational illustrations, not measurements or historical records.

## Selected views

![Spin analyzer · idealized 3D apparatus, slide 17](docs/media/spin-analyzer.jpg)

*Spin analyzer · idealized 3D apparatus, slide 17*

![CHSH analyzer angle geometry · idealized simulation, slide 29](docs/media/chsh-angles.jpg)

*CHSH analyzer angle geometry · idealized simulation, slide 29*

These are unmodified browser captures of the actual published v0.1.0 HTML; the illustrated apparatus and numerical outputs are educational models, not measurements. See [capture provenance](QA.md).

## Build and verify

```sh
python build.py
python -m unittest test_physics -v
```

The source is a reproducible snapshot with embedded generated runtime; it does not claim to include every upstream editable module. The independent Python companion checks the local CHSH bound, the ideal singlet correlation, the quantum value and Malus's law.

- [Roadmap and development scope](ROADMAP.md)
- [Contributor guidance](CONTRIBUTING.md)
- [Scientific sources and rights](REFERENCES.md)
- [Asset provenance](ASSET-INVENTORY.md)
- [QA and release notes](QA.md)
- [License scope](LICENSE_SCOPE.md)
- [Third-party notices](THIRD-PARTY-NOTICES.txt)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

The original authored code is MIT-licensed. Educational prose, diagrams and third-party components have distinct terms; see license scope. No full scientific articles or restricted materials are distributed.
