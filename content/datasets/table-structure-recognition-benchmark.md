---
title: Benchmarking of Table Structure Recognition Algorithms
kind: task
legacy: true
description: Benchmark task for table spotting and table structure recognition on the UW3 and UNLV datasets.
created: '2010-04-30'
lastmod: '2011-01-27'
wiki_title: Benchmarking of Table Structure Recognition Algorithms
aliases:
- /mediawiki/index.php/Benchmarking_of_Table_Structure_Recognition_Algorithms
---

## Description {#Description}

<img src="/mediawiki/images/Table_UNLV_UW3_Results.png" alt="" width="400"> Example results obtained.

The aim of this task is to benchmark different table spotting and table structure recognition algorithms. In the past, several algorithms have been developed for table recognition tasks and evaluated on different datasets [1-4]. Additionally different benchmarking measures have been used in the past by different researchers to evaluate the efficiency of their algorithms.

This task comprises 427 images from the publicly available UNLV dataset. We provide the table structure groundtruth and word bounding box results for these document images. These images from the UNLV dataset along with the ground truth XML files and word bounding box OCR files can be used to generate pixel accurate ground truth image files as described in [5]. Appropriate tools to generate these ground truth image files are provided below.

The competing algorithms need to produce the output in the XML format similar to the [sample ground truth](/datasets/uw3-unlv-table-ground-truth/ "Table Ground Truth for the UW3 and UNLV datasets"). Five example output from our t-recs algorithm are included in the set of samples provided for reference. The output from these algorithms are then used to produce result image files which are then compared by the evaluation framework to produce following benchmarking measures:

1. Correct Detections
2. Partial Detections
3. Over Segmentation
4. Under Segmentation
5. Missed
6. False Positives

at the following levels of abstraction:

1. Table
2. Rows
3. Columns
4. Cells
5. Row spanning cells
6. Column spanning cells
7. Row/column spanning cells.

The evaluation software provided below (segment_evaluation.sh, part of the T-truth package) expects ground truth images in the "evaluation/gt" folder and result images in the "evaluation/result" folder. The evaluation algorithm produces a file with the extension ".out" in the evaluation directory for each level of abstraction (table, row, column etc) with semicolon separated benchmarking measures in the following order:

- gt_img
- result_img
- GroundTruthComponents
- SegmentationComponents
- Number of OverSegmentations
- Number of UnderSegmentations
- Number of FalseAlarms
- OverSegmentedComponents
- UnderSegmentedComponents
- False Alarms
- Missed
- Correct
- Partial Matches

These benchmarking measures are described in [5].

## Related Dataset {#Related_Dataset}

- [UNLV Dataset](http://www.isri.unlv.edu/ISRI/OCRtk)

## Related Ground Truth Data {#Related_Ground_Truth_Data}

- [Table Ground Truth for the UW3 and UNLV datasets](/datasets/uw3-unlv-table-ground-truth/ "Table Ground Truth for the UW3 and UNLV datasets")

## Related Software {#Related_Software}

- [T-truth Software and Samples](http://www.iapr-tc11.org/dataset/TableGT_UW3_UNLV/t-truth.tar.gz) (4.5 Mb)

## References {#References}

1. T. Kieninger and A. Dengel, "Applying the T-RECS table recognition system to the business letter domain", Proceedings of the 6th IAPR International Conference on Document Analysis and Recognition, IEEE CS, pp. 518-522, 2001
2. J. Hu, R. Kashi, D. Lopresti, and G. Wilfong, "Medium-independent table detection", Proceedings of the 8th SPIE Conference on Document Recognition and Retrieval, pp. 291-302, 2000
3. S. Mandal, S. Chowdhury, A. Das, and B. Chanda, "A simple and effective table detection system from document images", International Journal on Document Analysis and Recognition, Vol. 8, Num. 2-3, pp. 172-182, 2006
4. B. Gatos, D. Danatsas, I. Pratikakis, and S. J. Perantonis, "Automatic table detection in document images", Proceedings of the International Conference on Advances in Pattern Recognition, pp. 612-621, 2005
5. Asif Shahab, Faisal Shafait, Thomas Kieninger and Andreas Dengel, "An Open Approach towards the benchmarking of table structure recognition systems", Proceedings of DAS’10, pp. 113-120, June 9-11, 2010, Boston, MA, USA

---
