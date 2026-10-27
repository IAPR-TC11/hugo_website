---
title: 'ChemInfty: Chemical Structure Ground Truth'
kind: ground-truth
legacy: true
description: At first, the images were recognized through our initial recognition engine, and the results were corrected manually. The result of this step is called…
keywords:
- Chemical Structure Recognition
- Diagram Recognition
- Character Recognition
created: '2010-05-13'
lastmod: '2011-01-27'
wiki_title: ChemInfty - Chemical Structure GT
aliases:
- /mediawiki/index.php/ChemInfty_-_Chemical_Structure_GT
---

## Keywords {#Keywords}

Chemical Structure Recognition, Diagram Recognition, Character Recognition

## Description {#Description}

At first, the images were recognized through our initial recognition engine, and the results were corrected manually. The result of this step is called the 'ChemInfty Graphical Structure GT' and it basically includes the positions of characters and lines.

Then using a separate software the 'ChemInfty Graphical Structure GT' was further processed to extract the chemical structure representation. The results of this step were also manually corrected and gave rise to the 'ChemInfty Chemical Structure GT'.

The file format used is the commonly used MDL SDF format, which is one of CTfile formats. The specification of the SDF format can be downloaded from [here](http://www.symyx.com/solutions/white_papers/ctfile_formats.jsp).

In addition to the complete dataset ground truth, a more [focused subset](http://www.iapr-tc11.org/dataset/ChemInfty/ChemInfty-SDFs-v100-focused-2010-06-30.zip) is supplied, selected to have only organic molecules with at least 5 heavy (non-hydrogen) atoms and molecular weight less than 1,000. This subset represents chemical structures which are potentially of interest to medicinal chemists and the pharmaceutical industry. Opening this subset was proposed and made by Igor Filippov. Many thanks go to Igor Filippov (<http://cactus.nci.nih.gov/osra/>).

## Related Dataset {#Related_Dataset}

- [Chem-Infty Dataset: A ground-truthed dataset of Chemical Structure Images](/datasets/cheminfty/ "Chem-Infty Dataset: A ground-truthed dataset of Chemical Structure Images")

## Related Tasks {#Related_Tasks}

None defined

## Submitted Files {#Submitted_Files}

- [ChemInfty Chemical Structure GT](http://www.iapr-tc11.org/dataset/ChemInfty/ChemInfty-SDFs-v100-2010-06-30.zip) (600KB)
- [Focused subset of ChemInfty Chemical Structure GT](http://www.iapr-tc11.org/dataset/ChemInfty/ChemInfty-SDFs-v100-focused-2010-06-30.zip) (356KB)

---
