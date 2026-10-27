---
title: Text and Non-Text Distinction in Online Handwritten Documents
kind: task
legacy: true
description: A system is to developed which may have to be trained on a set of documents referred to as training set. This system is able to decide for all strokes of…
created: '2010-06-28'
lastmod: '2011-01-27'
wiki_title: Text and Non-Text Distinction in Online Handwritten Documents
aliases:
- /mediawiki/index.php/Text_and_Non-Text_Distinction_in_Online_Handwritten_Documents
---

## Description {#Description}

A system is to developed which may have to be trained on a set of documents referred to as training set. This system is able to decide for all strokes of a document if they are part of text or part of non-text content elements in the document.

The fraction of strokes correctly classified by the system is the value of the stroke accuracy of this system. If the online documents are converted to an image, the fraction of pixels corresponding to the correctly classified strokes is the value of the pixel accuracy of this system.

In this task a stroke is considered to be a text stroke if, at any hierarchical level, it is annotated as formula or text line. Other strokes are labelled as non-text strokes. In this task marking elements are ignored.

## Evaluation Protocol {#Evaluation_Protocol}

The dataset is split into 5 disjoint sets each consisting of approximately 200 documents. No two documents from different sets were created by the same writer. The sets are indexed from 0 to 4. They are defined by 5 files listing the names of the contained documents. The set files are named 0.set, 1.set, 2.set, 3.set, and 4.set

Two different approaches to conduct experiments have been defined for this dataset:
1. Set 0 and 1 are used for the training, set 2 is used to validate system parameters, and set 3 is the test set.
2. A 4-fold cross validation where sets (0 + i) and (1 + i mod 4) are used for training, set (2 + i mod 4) for validation, and set (3 + i mod 4) for testing, for i = 0, . . . , 3.

Set 4 is used as an independent test set which should be used only once in a system.

## Related Dataset {#Related_Dataset}

- [IAM Online Document Database (IAMonDo-database)](/datasets/iamondo/ "IAM Online Document Database (IAMonDo-database)")

## Related Ground Truth Data {#Related_Ground_Truth_Data}

- [IAMonDo - Hierarchical Layout and Full Transcription](/datasets/iamondo-layout-transcription/ "IAMonDo - Hierarchical Layout and Full Transcription")

## References {#References}

1. E. Indermühle, H. Bunke, F. Shafait and T. Breuel. Text versus non-Text Distinction in Online Handwritten Documents. In Proc. 25th Symposium On Applied Computing, pages 3–7, 2010

1. E. Indermühle, M. Liwicki, H. Bunke. IAMonDo-database: an Online Handwritten Document Database with Non-uniform Contents. In Proc. Of Int. Workshop on Document Analysis Systems, pages 97-104, 2010

---
