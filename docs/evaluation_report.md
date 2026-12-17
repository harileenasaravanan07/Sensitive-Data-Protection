
# Sensitive Data Protection System
## Evaluation Report

### 1. Introduction

The Sensitive Data Protection System is designed to identify and mask sensitive information from text and uploaded files. The system supports eight categories of sensitive data: Aadhaar, PAN, Phone, Email, Payment Card, Password, API Key and Access Token.

This evaluation examines the detection performance of the implemented system using a synthetic test dataset.

### 2. Evaluation Objectives

- Measure the accuracy of sensitive data detection.
- Identify false positives and false negatives.
- Evaluate the system's ability to distinguish sensitive and non-sensitive inputs.
- Calculate Precision, Recall, F1 Score and False Positive Rate.

### 3. Test Dataset

A synthetic dataset containing 160 test cases was used.

| Test category | Number of cases |
|---|---:|
| Positive test cases | 80 |
| Negative test cases | 80 |
| Total | 160 |

The dataset covers all eight supported sensitive data categories. Positive cases contain expected sensitive information, while negative cases contain non-sensitive or near-match examples.

### 4. Evaluation Methodology

Each test case was processed using the system's detection engine.

The detected categories were compared with the expected categories.

The results were classified into:

- True Positive (TP): Sensitive information correctly detected.
- False Positive (FP): Non-sensitive information incorrectly detected.
- True Negative (TN): Non-sensitive information correctly ignored.
- False Negative (FN): Expected sensitive information not detected.

### 5. Evaluation Results

The evaluation produced the following results:

| Metric | Result |
|---|---:|
| Total test cases | 160 |
| True Positives | 80 |
| False Positives | 0 |
| True Negatives | 80 |
| False Negatives | 0 |
| Precision | 1.00 |
| Recall | 1.00 |
| F1 Score | 1.00 |
| False Positive Rate | 0.00 |

### 6. Result Analysis

The system correctly classified all 160 test cases in the current synthetic evaluation dataset.

- Precision of 1.00 indicates that all detected positive cases were correct.
- Recall of 1.00 indicates that all expected positive cases were detected.
- F1 Score of 1.00 indicates perfect precision and recall on this dataset.
- False Positive Rate of 0.00 indicates that no negative test cases were incorrectly classified as positive.

### 7. Conclusion

The evaluation demonstrates that the implemented detection engine performed successfully on the current synthetic test dataset.

All 80 positive cases and 80 negative cases were correctly classified. The results indicate that the implemented detection patterns and validation mechanisms are functioning as expected for the tested examples.

Further evaluation using larger and more diverse datasets is recommended to assess performance on varied real-world input patterns.

### 8. Limitations

- The evaluation uses synthetic test data rather than real-world sensitive information.
- Some test values and patterns may be repeated.
- The results do not guarantee perfect detection for all possible input formats.
- Additional testing is required for complex, ambiguous and previously unseen patterns.
