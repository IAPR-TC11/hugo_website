---
title: Ground Truth for LRDE DBD text line localization
kind: ground-truth
legacy: true
description: Text Lines Localization Information has been made available by applying text line localization algorithms. The size category of the text depends on the…
keywords:
- scanned
- magazine
- documents
- text line localization
created: '2013-05-30'
lastmod: '2013-07-03'
wiki_title: Ground Truth for LRDE DBD text line localization
aliases:
- /mediawiki/index.php/Ground_Truth_for_LRDE_DBD_text_line_localization
---

## Keywords {#Keywords}

scanned, magazine, documents, text line localization

## Description {#Description}

Text Lines Localization Information has been made available by applying text line localization algorithms. The size category of the text depends on the x-height and is considered with the following rule: 0 < small <= 30 < medium <= 55 < large < +inf

- 123 large text lines localization (clean)
- 320 medium text lines localization (clean).
- 9551 small text lines localization (clean).
- 123 large text lines localization (original).
- 320 medium text lines localization (original).
- 9551 small text lines localization (original).
- 123 large text lines localization (scanned).
- 320 medium text lines localization (scanned).
- 9551 small text lines localization (scanned).

The text lines dataset covers only a subset of the full-document dataset. It is generated from the binarization of the full-document images.
Text line localizations are stored as bounding box coordinates in text files.

\
Purpose of the three document qualities :

- Original : evaluate the binarization quality on perfect documents mixing text and images.
- Clean : evaluate the binarization quality on perfect document with text only.
- Scanned : evaluate the binarization quality on slightly degraded documents with text only.

## Related Dataset {#Related_Dataset}

- [LRDE Document Binarization Dataset (LRDE DBD)](/datasets/lrde-dbd/ "LRDE Document Binarization Dataset (LRDE DBD)")

## Related Tasks {#Related_Tasks}

- none

## Submitted Files {#Submitted_Files}

### Version 1.0 {#Version_1_0}

- [Text lines localization](http://www.iapr-tc11.org/dataset/LRDE/nouvel_obs_2402_textlines-1.0.zip) (9.8 Mb)

---
