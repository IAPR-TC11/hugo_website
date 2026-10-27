---
title: MSRA Text Detection 500 Database (MSRA-TD500)
kind: dataset
legacy: true
description: Figure 1. Typical images from MSRA-TD500. Notice the red rectangles. They indicate the texts within them are labelled as difficult (due to blur or…
keywords:
- Text Detection
- Natural Image
- Arbitrary Orientation
created: '2012-10-26'
lastmod: '2012-10-29'
wiki_title: MSRA Text Detection 500 Database (MSRA-TD500)
aliases:
- /mediawiki/index.php/MSRA_Text_Detection_500_Database_(MSRA-TD500)
---

## Contact Author {#Contact_Author}

Cong Yao\
Huazhong University of Science and Technology\
Email: yaocong2010@gmail.com

## Current Version {#Current_Version}

1.0

## Keywords {#Keywords}

Text Detection, Natural Image, Arbitrary Orientation

## Description {#Description}

<img src="/mediawiki/images/MSRA-TD500_Example.jpg" alt="" width="600"> Figure 1. Typical images from MSRA-TD500. Notice the red rectangles. They indicate the texts within them are labelled as difficult (due to blur or occlusion).

The MSRA Text Detection 500 Database (MSRA-TD500) is collected and released publicly as a benchmark to evaluate text detection algorithms, for the purpose of tracking the recent progresses in the field of text detection in natural images, especially the advances in detecting texts of arbitrary orientations.

The MSRA Text Detection 500 Database (MSRA-TD500) contains 500 natural images, which are taken from indoor (office and mall) and outdoor (street) scenes using a pocket camera. The indoor images are mainly signs, doorplates and caution plates while the outdoor images are mostly guide boards and billboards in complex background. The resolutions of the images vary from 1296x864 to 1920x1280.

The dataset is challenging because of both the diversity of the texts and the complexity of the background in the images. The text may be in different languages (Chinese, English or mixture of both), fonts, sizes, colors and orientations. The background may contain vegetation (e.g. trees and bushes) and repeated patterns (e.g. windows and bricks), which are not so distinguishable from text.

The dataset is divided into two parts: training set and test set. The training set contains 300 images randomly selected from the original dataset and the remaining 200 images constitute the test set. All the images in this dataset are fully annotated. The basic unit in this dataset is text line (see Figure 1) rather than word, which is used in the ICDAR datasets, because it is hard to partition Chinese text lines into individual words based on their spacing; even for English text lines, it is non-trivial to perform word partition without high level information.

## Metadata and Ground Truth Data {#Metadata_and_Ground_Truth_Data}

<img src="/mediawiki/images/MSRA-TD500_GT_Sample1.jpg" alt="" width="600"> Figure 2. Ground truth generation. (a) Human annotations. The annotators are required to locate and bound each text line using a four-vertex polygon (red dots and yellow lines). (b) Ground truth rectangles (green). The ground truth rectangle is generated automatically by fitting a minimum area rectangle using the polygon.

The procedure of ground truth generation is shown in Figure 2. While current evaluation methods for text detection are designed for horizontal texts only, we proposed a new evaluation protocol (see [[1]](#References) for details). Minimum area rectangles are used in our protocol because they (green rectangles in Figure 2 (b)) are much tighter than axis-aligned rectangles (red rectangles in Figure 2 (b)).

In particular, to accommodate difficult text (too small, occluded, blurry, or truncated) that is hard for text detection algorithms, each text instance considered to be difficult is given an additional “difficult” label (note the red rectangles in Figure 1). Detection misses of such difficult texts will not be punished.

### Format of the ground truth files {#Format_of_the_ground_truth_files}

<img src="/mediawiki/images/MSRA-TD500_GT_Sample2.jpg" alt="" width="600"> Figure 3. Illustration of the ground truth file format. The index field can be ignored. The difficult label is “1” if the text is labeled as “difficult” and “0” otherwise.

Each image in the database corresponds to a ground truth file, in which each line records the information of one text. The format of the ground truth files is illustrated in Figure 3.

---

## Related Tasks {#Related_Tasks}

### Text Detection in Natural Images {#Text_Detection_in_Natural_Images}

*Purpose:* To localize the positions and estimate the extents of texts in natural images

*Importance:* Understanding text information embedded in natural scene is of great importance, as it has a large number of applications, for instance, image understanding, image and video search, geo-locating, and navigation

*Evaluation Protocol:* The evaluation protocol is stated in detail in [[1]](#References).

## References {#References}

1. C. Yao, X. Bai, W. Liu, Y. Ma and Z. Tu. Detecting Texts of Arbitrary Orientations in Natural Images. CVPR 2012 [(PDF)](http://www.iapr-tc11.org/dataset/MSRA-TD500/Detecting_Texts_of_Arbitrary_Orientations_in_Natural_Images.pdf).

## Download {#Download}

### Version 1.0 {#Version_1_0}

- [The complete MSRA-TD500 dataset along with ground truth files](http://www.iapr-tc11.org/dataset/MSRA-TD500/MSRA-TD500.zip) (96 MB)

---
