[English](README.md) · [فارسی](README.fa.md)

# Quantum Entanglement — Bell & EPR

**Hossein Karbalaei Hadi** · Electrical engineering · Interactive scientific education

A Persian-first, standalone HTML presentation with 50 slides on the EPR paradox, spin, photon polarization, Bell inequalities, CHSH and the history of experimental tests. It preserves the educational narrative and browser runtime of the approved presentation while using original schematic artwork, synthetic scene textures and links to the primary research instead of reproducing third-party documents or images.

## Run offline

Download the [public release](https://github.com/Hosseinkarbalaei/quantum-bell-epr-public/releases), extract the offline ZIP, and open **EPR-Public.html** in a modern browser. Space/arrow keys navigate the presentation. WebGL is recommended. External research links need internet access.

The public edition differs from the private university master: no journal scans, full article translations, photographs, externally sourced research figures or real map tiles are bundled. All city geometry is schematic, and visuals are educational illustrations, not measurements or historical records.

## Build and verify

```sh
python build.py
python -m unittest test_physics -v
```

The source is a reproducible snapshot with embedded generated runtime; it does not claim to include every upstream editable module. The independent Python companion checks the local CHSH bound, the ideal singlet correlation, the quantum value and Malus's law.

- [Scientific sources and rights](REFERENCES.md)
- [Asset provenance](ASSET-INVENTORY.md)
- [QA and release notes](QA.md)
- [License scope](LICENSE_SCOPE.md)
- [Third-party notices](THIRD-PARTY-NOTICES.txt)

The original authored code is MIT-licensed. Educational prose, diagrams and third-party components have distinct terms; see license scope. No full scientific articles or restricted materials are distributed.
