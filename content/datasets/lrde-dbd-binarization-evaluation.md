---
title: Document Binarization Evaluation for LRDE DBD
kind: task
legacy: true
description: 'Pixel-wise evaluation: binarization outputs are compared to binarization ground-truth, pixel-wise. It is performed from binarization of “clean documents”.…'
keywords:
- scanned
- magazine
- documents
- binarization
created: '2013-05-30'
lastmod: '2013-07-03'
wiki_title: Document Binarization Evaluation for LRDE DBD
aliases:
- /mediawiki/index.php/Document_Binarization_Evaluation_for_LRDE_DBD
---

## Keywords {#Keywords}

scanned, magazine, documents, binarization

## Description {#Description}

Pixel-wise evaluation: binarization outputs are compared to binarization ground-truth, pixel-wise. It is performed from binarization of “clean documents”.

Purpose of the three document qualities :

- Original : evaluate the binarization quality on perfect documents mixing text and images.
- Clean : evaluate the binarization quality on perfect document with text only.
- Scanned : evaluate the binarization quality on slightly degraded documents with text only.

## Evaluation Protocol {#Evaluation_Protocol}

Binarization algorithms should handles PNG format as input and output images.

Binarization outputs must set background to False and objects to True.

Tools are provided to read and process all the data.

## Related Dataset {#Related_Dataset}

- [LRDE Document Binarization Dataset (LRDE DBD)](/datasets/lrde-dbd/ "LRDE Document Binarization Dataset (LRDE DBD)")

## Related Ground Truth Data {#Related_Ground_Truth_Data}

- [Ground Truth for LRDE DBD binarization](/datasets/lrde-dbd-binarization-ground-truth/ "Ground Truth for LRDE DBD binarization")

## Submitted Files {#Submitted_Files}

### Version 1.0 {#Version_1_0}

- [Tools for processing](http://www.iapr-tc11.org/dataset/LRDE/lrde-dbd-tools-1.0.zip) (0.08 Mb)

---
