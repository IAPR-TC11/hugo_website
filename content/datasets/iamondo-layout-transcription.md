---
title: 'IAMonDo: Hierarchical Layout and Full Transcription'
kind: ground-truth
legacy: true
description: 'Thumbnail of the InkAnno Software As ground truth the following entities have been identified, annotated, and transcribed: “text block”, “list”…'
keywords:
- Layout-analysis
- text-detection
- word spotting
- handwriting recognition
- recognition of document annotations
- text and non-text distinction
created: '2010-06-28'
lastmod: '2011-01-27'
wiki_title: IAMonDo - Hierarchical Layout and Full Transcription
aliases:
- /mediawiki/index.php/Hierarchical_Layout_and_Full_Transcription
- /mediawiki/index.php/IAMonDo_-_Hierarchical_Layout_and_Full_Transcription
---

## Keywords {#Keywords}

Layout-analysis, text-detection, word spotting, handwriting recognition, recognition of document annotations, text and non-text distinction

## Description {#Description}

<img src="/mediawiki/images/IAMonDo_Thumb.jpg" alt="" width="400"> Thumbnail of the InkAnno Software

As ground truth the following entities have been identified, annotated, and transcribed: “text block”, “list”, “diagram”, “table”, “drawing”, “formula”, “text line”, “word”, “arrow”, “structuring element”, “correction”, and several types of markings. These elements have been structured hierarchically such that, for example, the root entity “text block“ contains “text line” elements, which again contain “word” elements.

The annotation process has been conducted manually. A software tool (InkAnno) – created for this purpose – allows one to select multiple strokes, group them together to an entity, select a label to specify the content type, and type in the transcription. For the annotation of the documents the templates were used as guides for the segmentation and transcription which improved the accuracy of the ground truth.

The ground truth is stored along with the digital ink in the documents of the IAMonDo dataset.

For the annotation of the data in InkML the <traceView> element has been used. Trace view elements can refer to actual traces or can contain other trace views. This allows one to create a hierarchically structured view of the digital ink contained in a document.

The <traceView> elements accept multiple name-value pairs as annotations. The annotation with name equal to “type” was used to specify the content type and the annotation with name equal to “transcription” specifies the transcription, e.g. for words.
The structure of the annotation follows a strict definition which is specified in the file “annotationStructure.xml”.

## Related Dataset {#Related_Dataset}

- [IAM Online Document Database (IAMonDo-database)](/datasets/iamondo/ "IAM Online Document Database (IAMonDo-database)")

## Related Tasks {#Related_Tasks}

- [Text and Non-Text Distinction in Online Handwritten Documents](/datasets/iamondo-text-non-text-distinction/ "Text and Non-Text Distinction in Online Handwritten Documents")

## Submitted Files {#Submitted_Files}

The ground truth is stored along with the digital ink in the documents of the IAMonDo dataset. Download the IAMonDo dataset [here](/datasets/iamondo/ "IAM Online Document Database (IAMonDo-database)").

---
