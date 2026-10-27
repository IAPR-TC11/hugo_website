---
title: Character discovery in the sub-word shapes
kind: task
legacy: true
description: Labels for 15 characters are provided in the ground truth. For each character, a classifier is required to predict the presence of that character in each…
created: '2010-04-30'
lastmod: '2011-10-02'
wiki_title: Character discovery in the sub-word shapes
aliases:
- /mediawiki/index.php/Character_discovery_in_the_sub-word_shapes
---

## Proposed By {#Proposed_By}

<table>
<tbody><tr>
<td><p>Prof Mohamed Cheriet<br/> Synchromedia Laboratory<br/> ETS, Montréal, (QC) Canada<br/> H3C 1K3<br/> E-mail: mohamed.cheriet@etsmtl.ca<br/> Tel: +1(514)396-8972<br/> Fax: +1(514)396-8595</p>
</td>
<td>
</td>
<td><div><a href="/mediawiki/images/Synchromedia_logo.png"><img alt="" height="112" src="/mediawiki/images/Synchromedia_logo.png" width="200"/></a> <a href="http://www.synchromedia.ca/web/ets/" rel="nofollow"><b>Synchromedia Laboratory</b></a></div>
</td>
<td><div><a href="/mediawiki/images/Ets_logo.jpg"><img alt="" height="99" src="/mediawiki/images/Ets_logo.jpg" width="230"/></a> <a href="http://www.etsmtl.ca/" rel="nofollow"><b>École de technologie supérieure</b></a></div>
</td></tr></tbody></table>

## Description {#Description}

Labels for 15 characters are provided in the ground truth. For each character, a classifier is required to predict the presence of that character in each shape. Output of the classifier is binary. The evaluation for each character is carried out separately. The Balanced Error Rate (BER) is used as the performance measure (please see below for the details).

As a reference, the results can be compared to the published results available in Table 2 in [[1]](#References).
Evaluation Protocol
A cross-validation technique is proposed for the evaluation of this task. The average BER for each character is computed by repeating the training process for 10 times. In each run, the database is split into a training set and test set randomly. The training set consists of 80 percent of the database. The proposed method is trained using the training data, and its performance is computed over the test data in terms of BER.

The BER is defined as:

BER = 0.5\*(FP/(TN+FP) + FN/(FN+TP))

Where,

FP = False Positive\
TP = True Positive\
FN = False Negative\
TN = True Negative

The average BER is calculated over the 10 runs.

## Related Dataset and Ground Truth Data {#Related_Dataset_and_Ground_Truth_Data}

- [IBN SINA: A database for research on processing and understanding of Arabic manuscripts images](/datasets/ibn-sina/ "IBN SINA: A database for research on processing and understanding of Arabic manuscripts images") (originally proposed for v1.0 of the dataset)

## References {#References}

1. Reza Farrahi Moghaddam, Mohamed Cheriet, Mathias M. Adankon, Kostyantyn Filonenko, and Robert Wisnovsky, “IBN SINA: A database for research on processing and understanding of Arabic manuscripts images”, Proceedings of DAS’10, June 9-11, 2010, Boston, MA, USA

---
