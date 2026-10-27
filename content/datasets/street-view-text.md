---
title: The Street View Text Dataset
kind: dataset
legacy: true
description: The Street View Text (SVT) dataset was harvested from Google Street View. Image text in this data exhibits high variability and often has low resolution.…
keywords:
- Example images from the Street View Text dataset. OCR
- Real Scene
- Urban Scene
- Scene Text
- Word Spotting
- Scene Text Recognition
- Scene Text Detection
- Scene Text Localization
created: '2012-10-06'
lastmod: '2012-10-27'
wiki_title: The Street View Text Dataset
aliases:
- /mediawiki/index.php/The_Street_View_Text_Dataset
---

## Contact Author {#Contact_Author}

Kai Wang\
EBU3B, Room 4148\
Department of Comp. Sci. and Engr.\
University of California, San Diego\
9500 Gilman Drive, Mail Code 0404\
La Jolla, CA 92093-0404 \
Email: k@cs.ucsd.edu

## Current Version {#Current_Version}

1.0 (also available from the [Author's Web site](http://vision.ucsd.edu/~kai/svt/))

## Keywords {#Keywords}

<img src="/mediawiki/images/StreetViewText_Sample.jpg" alt="" width="400"> Example images from the Street View Text dataset.

OCR, Real Scene, Urban Scene, Scene Text, Word Spotting, Scene Text Recognition, Scene Text Detection, Scene Text Localization

## Description {#Description}

The Street View Text (SVT) dataset was harvested from Google Street View. Image text in this data exhibits high variability and often has low resolution. In dealing with outdoor street level imagery, we note two characteristics. (1) Image text often comes from business signage and (2) business names are easily available through geographic business searches. These factors make the SVT set uniquely suited for word spotting in the wild: given a street view image, the goal is to identify words from nearby businesses. More details about the data set can be found in our paper, Word Spotting in the Wild [[1]](#References). For our up-to-date benchmarks on this data, see our paper, End-to-end Scene Text Recognition [[2]](#References).

This dataset only has word-level annotations (no character bounding boxes) and should be used for

- cropped lexicon-driven word recognition and
- full image lexicon-driven word detection and recognition.

If you need character training data then you should look into the [Chars74K](http://vision.ucsd.edu/~kai/svt/#related) and the [ICDAR2003](/datasets/icdar-2003-robust-reading/) and [ICDAR2005](/datasets/icdar-2005-robust-reading/) datasets.

## Metadata and Ground Truth Data {#Metadata_and_Ground_Truth_Data}

<img src="/mediawiki/images/StreetViewText_Example.png" alt="" width="400"> **Task**: locate all the words in an image that appear in its lexicon. While there is other text in the image, only the lexicon words are to be detected. This contrasts from the more general OCR problem. **Lexicon**: *HOLIDAY, INN, EXPRESS, HOTEL, NEW, YORK, CITY, FIFTH, AVENUE, MICHAEL, FINA, CINEMA, CAFE, 45TH, STARBUCKS, BINDER, DAVID, DDS, MANHATTAN, DENTIST, BARNES, NOBLE, BOOKSELLERS, AVE, ART, BROWN, INTERNATIONAL, PEN, SHOP, MORTON, THE, STEAKHOUSE, DISHES, BUILD, BEAR, WORKSHOP, HARVARD, CLUB, CORNELL, PACE, UNIVERSITY, LENSCRAFTERS, SETTE, FOSSIL, STORE, 5TH, JEWEL, INDIA, RESTAURANT, KELLARI, TAVERNA, YACHT*

We used Amazon's Mechanical Turk to harvest and label the images from Google Street View. To build the data set, we created several Human Intelligence Tasks (HITs) to be completed on Mechanical Turk.

### Harvest images {#Harvest_images}

Workers are assigned a unique city and are requested to acquire 20 images that contain text from Google Street view. They were instructed to: (1) perform a Search Nearby:\* on their city, (2) examine the businesses in the search results, and (3) look at the associated street view for images containing text from the business name. If words are found, they compose the scene to minimize skew, save a screen shot, and record the business name and address.

### Image annotation {#Image_annotation}

Workers are presented with an image and a list of candidate words to label with bounding boxes. This contrasts with the ICDAR Robust Reading data set in that we only label words associated with businesses. We used Alex Sorokin's Annotation Toolkit to support bounding box image annotation. For each image, we obtained a list of local business names using the Search Nearby:\* in Google Maps at the image's address. We stored the top 20 business results for each image, typically resulting in 50 unique words. To summarize, the SVT data set consists of images collected from Google Street View, where each image is annotated with bounding boxes around words from businesses around where the image was taken.

The annotations are in XML using tags similar to those from the [ICDAR 2003 Robust Reading Competition](http://algoval.essex.ac.uk/icdar/Datasets.html).

---

## References {#References}

1. Kai Wang, Boris Babenko and Serge Belongie, "End-to-end Scene Text Recognition", [ICCV 2011](http://www.iccv2011.org/), Barcelona, Spain [(PDF)](http://www.iapr-tc11.org/dataset/SVT/wang_iccv2011.pdf). Galleries: [ICDAR](http://vision.ucsd.edu/~kai/grocr/icdar/gallery.html), [SVT](http://vision.ucsd.edu/~kai/grocr/svt/gallery.html).

1. Kai Wang and Serge Belongie, "Word Spotting in the Wild", [ECCV 2010](http://www.ics.forth.gr/eccv2010/intro.php), Heraklion, Crete, Greece [(PDF)](http://www.iapr-tc11.org/dataset/SVT/wang_eccv2010.pdf).

## Download {#Download}

### Version 1.0 {#Version_1_0}

- [The complete Street View Text dataset along with annotations](http://www.iapr-tc11.org/dataset/SVT/svt.zip) (118 MB)

---
