---
title: Document Binarization Evaluation for LRDE DBD
created: '2013-05-30'
lastmod: '2013-07-03'
wiki_title: Document Binarization Evaluation for LRDE DBD
aliases:
- /mediawiki/index.php/Document_Binarization_Evaluation_for_LRDE_DBD
---

## Keywords

scanned, magazine, documents, binarization

## Description

Pixel-wise evaluation: binarization outputs are compared to binarization ground-truth, pixel-wise. It is performed from binarization of “clean documents”.

Purpose of the three document qualities :

- Original : evaluate the binarization quality on perfect documents mixing text and images.
- Clean : evaluate the binarization quality on perfect document with text only.
- Scanned : evaluate the binarization quality on slightly degraded documents with text only.

## Evaluation Protocol

Binarization algorithms should handles PNG format as input and output images.

Binarization outputs must set background to False and objects to True.

Tools are provided to read and process all the data.

## Related Dataset

- [LRDE Document Binarization Dataset (LRDE DBD)](/resources/datasets/legacy/lrde-document-binarization-dataset-lrde-dbd/ "LRDE Document Binarization Dataset (LRDE DBD)")

## Related Ground Truth Data

- [Ground Truth for LRDE DBD binarization](/resources/datasets/legacy/ground-truth-for-lrde-dbd-binarization/ "Ground Truth for LRDE DBD binarization")

## Submitted Files

### Version 1.0

- [Tools for processing](http://www.iapr-tc11.org/dataset/LRDE/lrde-dbd-tools-1.0.zip) (0.08 Mb)

---
