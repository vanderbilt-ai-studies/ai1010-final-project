# Result: compound-name check against PubChem (source check)

- **Commit:** `a68c9a1990bb081bc81a12ec4c52babc5d1a1aff`
- **Run at:** 2026-12-10T16:36:41-06:00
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
| T1 | substrate | `CBr` | bromomethane | bromomethane | SAME |
| T1 | student's product | `CCO` | ethanol | ethanol | SAME |
| T2 | substrate | `CC(C)(C)Br` | 2-bromo-2-methylpropane | 2-bromo-2-methylpropane | SAME |
| T2 | student's product | `CCC(C)(C)O` | 2-methylbutan-2-ol | 2-methylbutan-2-ol | SAME |
| T3 | product | `COC(C)(C)C` | 2-methoxy-2-methylpropane | 2-methoxy-2-methylpropane | SAME |
| T4 | product | `CO` | methanol | methanol | SAME |
| T5 | substrate | `CC(C)(C)O` | 2-methylpropan-2-ol | 2-methylpropan-2-ol | SAME |
| T5 | product | `C=C(C)C` | 2-methylprop-1-ene | 2-methylprop-1-ene | SAME |
| T15 | substrate | `CC(=O)O` | acetic acid | acetic acid | SAME |
| T16 | product | `COC` | methoxymethane | methoxymethane | SAME |
| T17 | diene | `C=CC=C` | buta-1,3-diene | buta-1,3-diene | SAME |
| T17 | product | `C1=CCCCC1` | cyclohexene | cyclohexene | SAME |
| T18 | product | `CBr` | bromomethane | bromomethane | SAME |
| T19 | substrate | `C=CC(C)C(C)C=C` | 3,4-dimethylhexa-1,5-diene | 3,4-dimethylhexa-1,5-diene | SAME |
| T19 | product | `CC=CCCC=CC` | octa-2,6-diene | octa-2,6-diene | SAME |
