---
title: 'Chem-Infty Dataset: A ground-truthed dataset of Chemical Structure Images'
kind: dataset
legacy: true
description: This dataset consists of chemical images (dataset) and their chemical meaning (see ground truth section). The 5727 chemical images were randomly collected…
keywords:
- Optical Chemical Structure Recognition
- Graphical Documents
- Symbols
created: '2010-06-28'
lastmod: '2011-01-27'
wiki_title: 'Chem-Infty Dataset: A ground-truthed dataset of Chemical Structure Images'
aliases:
- /mediawiki/index.php/Chem-Infty_Dataset:_A_ground-truthed_dataset_of_Chemical_Structure_Images
---

## Contact Author {#Contact_Author}

Koji Nakagawa(kn[at]kyudai.jp),\
Faculty of Mathematics, \
Kyushu University, \
JAPAN

Akio Fujiyoshi(fujiyosi[at]mx.ibaraki.ac.jp), \
Department of Computer and Information Sciences, \
Ibaraki University, \
JAPAN

Masakazu Suzuki(suzuki[at]math.kyushu-u.ac.jp), \
Faculty of Mathematics, \
Kyushu University, \
JAPAN

## License {#License}

[<img src="/mediawiki/images/CreativeCommons_Attribution_NonComerce_NoDerivatives_88x31.png" alt="Creative Commons License" width="88">](http://creativecommons.org/licenses/by-nc-nd/2.1/jp/ "Creative Commons License")

This work is licensed under a [Creative Commons Attribution-Noncommercial-No Derivative Works 2.1 Japan License](http://creativecommons.org/licenses/by-nc-nd/2.1/jp/)

## Current Version {#Current_Version}

1.0

## Keywords {#Keywords}

Optical Chemical Structure Recognition, Graphical Documents, Symbols

## Description {#Description}

<img src="/mediawiki/images/ChemInfty_Thumb.png" alt="ChemInfty Thumb.png" width="200">

This dataset consists of chemical images (dataset) and their chemical meaning (see ground truth section). The 5727 chemical images were randomly collected from Japanese published patent applications in the year 2008.

- Number of samples in the dataset: 869
- File format: TIFF format images including binary and greyscale.
- File Name Convention: The file names of image files and the meta data have the following name convention:
  - 2008XXXXXX_N_chem.tif: a TIFF file
  - 2008XXXXXX_N_chem.sdf: the meta data of 2008XXXXXX_NNN_chem.tif
  - The string '2008XXXXXX' expresses the patent ID and 'N' expresses the ‘N’-th elements of the multi-tiff file (See Reference [1]).

When you use or distribute this dataset, please inform the authors of your contact information (Name, Affiliation, E-mail address).

Disclaimer: Although the authors tried their best to provide an error-free dataset, there might be some incorrect data. If you encounter any such errors, please report them back to the authors so that the data can be updated.

## Related Datasets {#Related_Datasets}

- [CLiDE (Chemical Literature Data Extraction)](http://www.simbiosys.ca/clide/validation.html) Validation Set.
- [OSRA: Optical Structure Recognition](http://cactus.nci.nih.gov/osra/). Validation data of US Patent.

## Related Ground Truth Data {#Related_Ground_Truth_Data}

- [ChemInfty - Chemical Structure GT](/datasets/cheminfty-ground-truth/ "ChemInfty - Chemical Structure GT")

## Related Tasks {#Related_Tasks}

None defined

## References {#References}

1. Koji Nakagawa, Akio Fujiyoshi, and Masakazu Suzuki. Ground-Truthed Dataset of Chemical Structure Images in Japanese Published Patent Applications. In the proceedings of the 9th International Workshop on Document Analysis Systems (DAS'2010), pp 455-462, June 9-11, 2010, Boston, MA, USA.
2. Akio Fujiyoshi, Koji Nakagawa, and Masakazu Suzuki. Robust Recognition Method of Chemical Structure Images for Japanese Published Patent Applications. Available as a short paper in the web page of the 9th International Workshop on Document Analysis Systems (DAS'2010), June 9-11, 2010, Boston, MA, USA.
3. [CTfile Formats Specification](http://www.symyx.com/solutions/white_papers/ctfile_formats.jsp)

## Submitted Files {#Submitted_Files}

### Version 1.0 {#Version_1_0}

- [ChemInfty Dataset](http://www.iapr-tc11.org/dataset/ChemInfty/ChemInfty-TIFFs-v100-2010-06-30.zip) (69MB)

---
