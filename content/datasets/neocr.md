---
title: 'NEOCR: Natural Environment OCR Dataset'
kind: dataset
legacy: true
description: The NEOCR dataset contains 659 real world images with 5238 annotated bounding boxes (textfields). The images were taken by several people independently…
keywords:
- OCR
- Natural Scene
- Scene Text
- Word Spotting
- Scene Text Recognition
- Scene Text Detection
- Scene Text Localization
created: '2011-10-02'
lastmod: '2011-10-04'
wiki_title: 'NEOCR: Natural Environment OCR Dataset'
aliases:
- /mediawiki/index.php/NEOCR:_Natural_Environment_OCR_Dataset
---

## Contact Author {#Contact_Author}

Robert Nagy\
University of Erlangen-Nuremberg\
Chair for Computer Science 6 (Data Management)\
Matrensstr. 3\
D-91058 Erlangen\
Germany\
Email: robert[dot]nagy [at] cs[dot]fau[dot]de

## Current Version {#Current_Version}

<img src="/mediawiki/images/Neocr_examples.jpg" alt="" width="400"> Example images from the NEOCR dataset. Note that the dataset also includes images with text in different languages, text with vertical character arrangement, light text on dark and dark text on light background, occlusion, good and bad contrast..

<img src="/mediawiki/images/Neocr_examples_bb.jpg" alt="" width="400"> Example of different text characteristics present in images of the NEOCR dataset, along with ground truth bounding boxes and distortion quadrangles.

<img src="/mediawiki/images/Neocr_labeling_screenshot.jpg" alt="" width="400"> The [LabelMe](http://labelme.csail.mit.edu/) interface used for ground truthing.

1.0 (also available from the [NEOCR Web site](http://www6.cs.fau.de/research/projects/pixtract/neocr/))

## Keywords {#Keywords}

OCR, Natural Scene, Scene Text, Word Spotting, Scene Text Recognition, Scene Text Detection, Scene Text Localization

## Description {#Description}

The NEOCR dataset contains 659 real world images with 5238 annotated bounding boxes (textfields). The images were taken by several people independently from the dataset, so the dataset covers a broad range of characteristics which distinguish real world images from scanned documents. All text recognizable by humans has been annotated for all images. The dataset creation process was stopped when for each metadata dimension at least 100 textfields were included in the dataset.

The ground truth contains not only the visible text, but also distortion quadrangles, which enclose the visible text much more precisely than bounding boxes. The dataset is enriched with metadata consisting of brightness, contrast, inversion, texture, resolution, noise, blur, distortion, rotation, character arrangement, occlusion, typeface and language information. The annotation is provided in XML based on the schema of LabelMe.

## Metadata and Ground Truth Data {#Metadata_and_Ground_Truth_Data}

The annotation was created manually by an adaptation of the LabelMe annotation tool. All text visible and recognizable by humans has been annotated for all images. The annotation is provided in XML, the schema of LabelMe was extended to our needs. The extended XMLschema is also provided as part of the dataset. Metadata is provided globally and locally.

Global image metadata includes the filename, folder, source information, image width, height, depth, brightness and contrast. Textfield (local, bounding box) metadata contains the visible text and optical, geometrical and typographical characteristics. Bounding boxes are rectangular and parallel to the axes. Additionally distortion quadrangles are provided which enclose the visible text more precisely.

Optical characteristics include texture, brightness, contrast, inversion, resolution, noise and blur information. Texture, noise and inversion were annotated manually, the rest was computed automatically using ImageMagick. Geometrical characteristics cover distortion, rotation, character arrangement and occlusion information. Typographical characteristics contain typeface and language metadata. Please see the CBDAR paper [[1]](#References), the technical report [[2]](#References) or the [metadata documentation](http://www.iapr-tc11.org/dataset/NEOCR/neocr_metadata_doc.pdf) for further details on the metadata.

## Related Tasks {#Related_Tasks}

- [Text Recognition in Natural Scenes](/datasets/natural-scene-text-recognition/ "Text Recognition in Natural Scenes")

## References {#References}

1. R. Nagy, A. Dicker and K. Meyer‐Wegener, "NEOCR: A Configurable Dataset for Natural Image Text Recognition". In CBDAR Workshop 2011 at ICDAR 2011. pp. 53‐58, September 2011. [(PDF)](http://www.iapr-tc11.org/dataset/NEOCR/cbdar_paper.pdf), [(Presentation)](http://www.iapr-tc11.org/dataset/NEOCR/cbdar_presentation.pdf)
2. R. Nagy, A. Dicker, and K. Meyer‐Wegener, "Definition and Evaluation of the NEOCR Dataset for Natural‐Image Text Recognition". University of Erlangen, Dept. of Computer Science, Technical Reports, CS‐2011‐07, September 2011. [(PDF)](http://www.iapr-tc11.org/dataset/NEOCR/neocr_techrep.pdf)

## Submitted Files {#Submitted_Files}

### Disclaimer {#Disclaimer}

By downloading and using the dataset you agree to acknowledge it's source and cite the above papers in related publications. Please link to the authors' Web page of the set as <http://www6.cs.fau.de/neocr>.

### Version 1.0 {#Version_1_0}

- [The complete NEOCR dataset with annotations](http://www.iapr-tc11.org/dataset/NEOCR/neocr_dataset.tar.gz) (1.3 GB)
- Disjoint split of the NEOCR images for training and testing [Test Set Image Listing](http://www.iapr-tc11.org/dataset/NEOCR/test.txt) (5 KB), [Training Set Image Listing](http://www.iapr-tc11.org/dataset/NEOCR/train.txt) (5 KB)
- [The NEOCR XML-Schema definitions for the annotations](http://www.iapr-tc11.org/dataset/NEOCR/annotation.xsd) (10 KB)
- [NEOCR Metadata Documentation PDF](http://www.iapr-tc11.org/dataset/NEOCR/neocr_metadata_doc.pdf) (7.5 MB)

---
