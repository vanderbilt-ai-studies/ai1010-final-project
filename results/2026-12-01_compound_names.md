# Result: compound-name check against PubChem (source check)

- **Commit:** `d6bb40f4e38acb62ca05c9166dee552e016844f3`
- **Run at:** 2026-12-01T17:08:02-06:00
- **Command:** `python scripts/check_names.py --record`
- **Source:** PubChem PUG REST, IUPAC name for each SMILES (only the SMILES were sent)
- **What this shows:** whether each SMILES in a case file is the compound the case names. It does **not** show that the case matches the textbook's drawing.

| Case | Role | SMILES | Name the case claims | PubChem IUPAC name (raw) | Result |
|---|---|---|---|---|---|
| T6 | substrate (R = CH3) | `CCCCCCC(C)OS(=O)(=O)OC` | methyl octan-2-yl sulfate | (no name) | DIFFERENT NAME: check by hand |
| T6 | product | `CCCCCCC(C)O` | octan-2-ol | octan-2-ol | SAME |
| T7 | substrate | `C1CC1OC(C)(C)C` | tert-butyl cyclopropyl ether | (2-methylpropan-2-yl)oxycyclopropane | DIFFERENT NAME: check by hand |
| T7 | product | `CC(C)(C)O` | 2-methylpropan-2-ol | 2-methylpropan-2-ol | SAME |
| T8 | substrate | `CC(C)(C)OOC(C)=O` | tert-butyl peroxyacetate | tert-butyl ethaneperoxoate | DIFFERENT NAME: check by hand |
| T8 | product | `C1CC1OC(C)(C)C` | tert-butyl cyclopropyl ether | (2-methylpropan-2-yl)oxycyclopropane | DIFFERENT NAME: check by hand |
| T9 | substrate | `BrC1C=CCC1` | 3-bromocyclopentene | 3-bromocyclopentene | SAME |
| T9 | product | `BrC1CCCC1Br` | 1,2-dibromocyclopentane | 1,2-dibromocyclopentane | SAME |
| T10 | substrate | `CC(C)(C)Br` | 2-bromo-2-methylpropane | 2-bromo-2-methylpropane | SAME |
| T10 | product | `C=C(C)C` | 2-methylprop-1-ene | 2-methylprop-1-ene | SAME |
| T11 | substrate | `CC(C)(Br)C(C)CC` | 2-bromo-2,3-dimethylpentane | 2-bromo-2,3-dimethylpentane | SAME |
| T11 | product | `CC(C)=C(C)CC` | 2,3-dimethylpent-2-ene | 2,3-dimethylpent-2-ene | SAME |
| T12 | product | `CCC(C)(O)C(C)C` | 2,3-dimethylpentan-3-ol | 2,3-dimethylpentan-3-ol | SAME |
| T13 | substrate | `CC(Br)C(C)C` | 2-bromo-3-methylbutane | 2-bromo-3-methylbutane | SAME |
| T13 | student's product | `CC(O)C(C)C` | 3-methylbutan-2-ol | 3-methylbutan-2-ol | SAME |
| T14 | product | `CCC(C)(C)O` | 2-methylbutan-2-ol | 2-methylbutan-2-ol | SAME |
## Notes on the rows that are not SAME (written by hand after the run)

- **T7 substrate and T8 product, `C1CC1OC(C)(C)C`:** PubChem's "(2-methylpropan-2-yl)oxycyclopropane" is the systematic name for tert-butyl cyclopropyl ether ((CH3)3C–O–cyclopropyl). Same compound; the SMILES is correct.
- **T8 substrate, `CC(C)(C)OOC(C)=O`:** "tert-butyl ethaneperoxoate" is the systematic name for tert-butyl peroxyacetate (CH3C(=O)–O–O–C(CH3)3). Same compound; the SMILES is correct.
- **T6 substrate, `CCCCCCC(C)OS(=O)(=O)OC`:** not in PubChem, so it has no name there. That is expected: the book draws the group on the sulfate as a generic R, and the case uses CH3 to make the SMILES concrete. RDKit gives the formula C9H20O4S, which is right for methyl octan-2-yl sulfate (octan-2-yl–O–SO2–O–CH3).

**Conclusion:** all 16 SMILES are the compounds the cases claim. This confirms the SMILES, not that T10 and T11 match the textbook's drawings.
