---
title: Harbin Institute of Technology Opening Recognition Corpus for Chinese Characters (HIT-OR3C)
kind: dataset
legacy: true
description: Example of characters in the dataset HIT_OR3C is a dataset of handwritten Chinese characters. Both online and offline information is available. The…
keywords:
- HIT-OR3C
- Online handwriting
- Chinese
- characters
- documents
- Character recognition corpus
created: '2010-04-30'
lastmod: '2011-01-27'
wiki_title: Harbin Institute of Technology Opening Recognition Corpus for Chinese Characters (HIT-OR3C)
aliases:
- /mediawiki/index.php/Harbin_Institute_of_Technology_Opening_Recognition_Corpus_for_Chinese_Characters_(HIT-OR3C)
---

## Contact Author {#Contact_Author}

Dr Qingcai Chen\
Shenzhen Graduate School,\
Harbin Institute of Technology.\
Shenzhen, P.R. China 518055\
Email: qingcai.chen@hitsz.edu.cn\
Tel: +86 755 26033475

Shusen Zhou\
Harbin Institute of Technology.\
Shenzhen, P.R. China 518055\
Email: zhoushusen@gmail.com

## Current Version {#Current_Version}

1.1

## Keywords {#Keywords}

HIT-OR3C, Online handwriting, Chinese, characters, documents, Character recognition corpus

## Description {#Description}

<img src="/mediawiki/images/Dataset_OR3C_Thumbnail.jpg" alt="" width="400"> Example of characters in the dataset

HIT_OR3C is a dataset of handwritten Chinese characters. Both online and offline information is available. The characters have been collected using a handwriting pad and are recorded and labelled automatically via the handwriting document collection software: OR3C Toolkit. The software used to collect the characters is also made available (supplied version is in Chinese).

The dataset is organised in 5 subsets: 4 subsets of characters [Digit (1-10), Letter (11-62), GB1 (63-3817), GB2 (3818-6825)], and 1 subset of documents.

The 4 subsets of characters contain 6,825 classes produced by 122 subjects and 832,650 samples in total. A single file per subject is provided for online data and a single file per subject for offline data (see below for the file format used). The different subsets are defined as index ranges within these files.

The document corpus corresponds to 10 news articles that contain in total 77,168 samples drawn from 2,442 classes and produced by 20 subjects. The document captured data have been post-processed and split into individual characters, the characters resized to 128 x 128 pixels and stored sequentially in a single image and a single vector file, similarly to the first four subsets.

The dataset contains 909,818 images. The total size of the dataset is 15.5 GB (1125 Mb compressed).

There are three file formats, defined by ourselves and introduced in the related documents. The individual character images are 128 x 128 greyscale.

## Metadata {#Metadata}

For each image, a label is provided. The labels of digits and letters are encoded in ASCII; the labels of Chinese characters are encoded in GB2312 80. The label file is in every folder and named “labels.txt”.

## Related Ground Truth Data {#Related_Ground_Truth_Data}

N/A

## Related Tasks {#Related_Tasks}

- [Handwriting recognition for Chinese characters](/datasets/hit-or3c-handwriting-recognition/ "Handwriting recognition for Chinese characters")

## References {#References}

1. S. Zhou, Q. Chen, X. Wang, “HIT-OR3C: An Opening Recognition Corpus for Chinese Characters”, DAS 2010, to appear

## Version Correspondence {#Version_Correspondence}

<table>
<tbody><tr>
<th>Dataset
</th>
<th>Task
</th></tr>
<tr>
<td align="center">V1.0
</td>
<td align="center" rowspan="2">V1.0
</td></tr>
<tr>
<td align="center">V1.1
</td></tr></tbody></table>

## Submitted Files {#Submitted_Files}

### Version 1.1 {#Version_1_1}

#### Files {#Files}

- [Offline Characters](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.1/OR3C/offline/character.rar) (807 Mb)

- [Offline Documents](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.1/OR3C/offline/document.rar) (120 Mb)

- [Online Characters](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.1/OR3C/online/character.rar) (146 Mb)

- [Online Documents](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.1/OR3C/online/document.rar) (21 Mb)

- File Format Specification ([English](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C/online/File%20style(English).doc) or [Chinese](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C/online/File%20style(Chinese).doc))

- [Source Code for using the dataset (C++, java, MatLab)](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C/source%20code.zip)

- HIT-OR3C Toolkit ([English](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C%20Toolkit/English%20Version/Toolkit.rar), [Chinese](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C%20Toolkit/Chinese%20Version/Toolkit.rar))

- HIT-OR3C Toolkit manual ([English](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C%20Toolkit/English%20Version/HIT-OR3C%20Toolkit%20operation%20instructions(English).pdf), [Chinese](http://www.iapr-tc11.org/dataset/OR3C_DAS2010/v1.0/OR3C%20Toolkit/Chinese%20Version/HIT-OR3C%20Toolkit%20operation%20instructions(Chinese).pdf))

---
