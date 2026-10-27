---
title: LRDE Document Binarization Dataset (LRDE DBD)
kind: dataset
legacy: true
description: The dataset is also available at http://www.lrde.epita.fr/cgi-bin/twiki/view/Olena/DatasetDBD This dataset is composed of documents images extracted from…
keywords:
- Document binarization
- Magazine
- Scanned
created: '2013-05-30'
lastmod: '2013-07-03'
wiki_title: LRDE Document Binarization Dataset (LRDE DBD)
aliases:
- /mediawiki/index.php/LRDE_Document_Binarization_Dataset_(LRDE_DBD)
---

## Contact Author {#Contact_Author}

Thierry Géraud – thierry.geraud@lrde.epita.fr\
EPITA Research and Development Laboratory (LRDE)\
14-16 rue Voltaire F-94276 Le Kremlin-Bicetre France

## Copyright {#Copyright}

LRDE is the copyright holder of all the images included in the dataset except for the original documents subset which are copyrighted from [Le Nouvel Observateur](http://www.nouvelobs.com/). This work is based on the French magazine Le Nouvel Observateur, issue 2402, November 18th-24th, 2010.

You are allowed to reuse these documents for research purpose for evaluation and illustration. If so, please specify the following copyright: "Copyright (c) 2012. EPITA Research and Development Laboratory (LRDE) with permission from Le Nouvel Observateur". You are not allowed to redistribute this dataset.

If you use this dataset, please also cite the most appropriate paper from this list:

- [Efficient Multiscale Sauvola's Binarization. In International Journal of Document Analysis and Recognition (IJDAR), 2013](http://www.lrde.epita.fr/cgi-bin/twiki/view/Publications/201302-IJDAR)
- [The SCRIBO Module of the Olena Platform: a Free Software Framework for Document Image Analysis. In the proceedings of the 11th International Conference on Document Analysis and Recognition (ICDAR), 2011.](http://www.lrde.epita.fr/cgi-bin/twiki/view/Publications/201109-ICDAR)

This data set is provided "as is" and without any express or implied warranties, including, without limitation, the implied warranties of merchantability and fitness for a particular purpose.

## Current Version {#Current_Version}

1.0

## Keywords {#Keywords}

Document binarization, Magazine, Scanned

## Description {#Description}

The dataset is also available at <http://www.lrde.epita.fr/cgi-bin/twiki/view/Olena/DatasetDBD>

This dataset is composed of documents images extracted from the same French magazine: Le Nouvel Observateur, issue 2402, November 18th-24th, 2010.

The provided dataset is composed of 375 Full-Document Images (A4 format, 300-dpi resolution)

- 125 numerical "original documents" extracted from a PDF, with full OCR groundtruth.
- 125 numerical "clean documents" created from the "original documents" where images have been removed.
- 125 "scanned documents" based on the "clean documents". They have been printed, scanned and registered to match the "clean documents".

Purpose of the three document qualities:

- Original : evaluate the binarization quality on perfect documents mixing text and images.
- Clean : evaluate the binarization quality on perfect document with text only.
- Scanned : evaluate the binarization quality on slightly degraded documents with text only.

## Ground Truth Data {#Ground_Truth_Data}

- [Ground Truth for LRDE DBD text line localization](/datasets/lrde-dbd-text-line-ground-truth/ "Ground Truth for LRDE DBD text line localization")
- [Ground Truth for LRDE DBD binarization](/datasets/lrde-dbd-binarization-ground-truth/ "Ground Truth for LRDE DBD binarization")
- [Ground Truth for LRDE DBD OCR](/datasets/lrde-dbd-ocr-ground-truth/ "Ground Truth for LRDE DBD OCR")

## Related Tasks {#Related_Tasks}

- [Document Binarization Evaluation for LRDE DBD](/datasets/lrde-dbd-binarization-evaluation/ "Document Binarization Evaluation for LRDE DBD")
- [OCR Evaluation for LRDE DBD](/datasets/lrde-dbd-ocr-evaluation/ "OCR Evaluation for LRDE DBD")

## Software {#Software}

- A setup script is provided to download and configure the benchmarking environment. This is the recommanded way to run this benchmark. Note that this script also includes features to update the dataset if a new version is released.
- A Python script is provided to launch the benchmark and compute scores.
- C++ programs (and sources) are provided for performing evaluations and reading ground-truth data.
- 6 binarization algorithms (and their respective C++ sources) are provided and compiled to run this benchmark on their results.

Minimum requirements: 5GB of free space, Linux (Ubuntu, Debian, …)

Dependencies: Python 2.7, tesseract-ocr, tesseract-ocr-fra, git, libgraphicsmagick++1-dev, graphicsmagick-imagemagick-compat, graphicsmagick-libmagick-dev-compat, build-essential. libtool. automake, autoconf. g++-4.6, libqt4-dev (installed automatically with the setup script on Ubuntu and Debian).

## References {#References}

- G. Lazzara, T. Géraud. Efficient Multiscale Sauvola's Binarization. In International Journal of Document Analysis and Recognition 2013 [<http://www.lrde.epita.fr/cgi-bin/twiki/view/Publications/201302-IJDAR>]

## Submitted Files {#Submitted_Files}

### Version 1.0 {#Version_1_0}

Please refer to <http://www.lrde.epita.fr/cgi-bin/twiki/view/Olena/DatasetDBD> for downloading the files from the origninal datasets site.

- [Original images](http://www.iapr-tc11.org/dataset/LRDE/nouvel_obs_2402_orig-1.0.zip) (213 Mb)
- [Clean Documents images](http://www.iapr-tc11.org/dataset/LRDE/nouvel_obs_2402_clean-1.0.zip) (67 Mb)
- [Scanned Documents](http://www.iapr-tc11.org/dataset/LRDE/nouvel_obs_2402_scanned-1.0.zip) (583 Mb)

---
