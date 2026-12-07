# Test Results (Sample Photos)

Ye tests dataset ki photos par kiye gaye hain. Model ne in photos ko train mein bhi dekha hai, is liye numbers optimistic ho sakte hain. Sahi accuracy classifier notebook ke test split se aati hai (wheat lagbhag 80%, sugarcane lagbhag 79%).

| Test | Crop | Photo | Actual disease | Predicted disease | Confidence | Affected area | Severity | Low confidence? |
|---|---|---|---|---|---|---|---|---|
| 1 | Wheat | YellowRust (1).png | Yellow Rust | Yellow Rust | 88.3% | 23% | Moderate | No |
| 2 | Wheat | BrownRust (1).png | Brown Rust | Brown Rust | 92.9% | 50.5% | Severe | No |
| 3 | Wheat | Maildew (27).png | Powdery Mildew | Healthy | 80.5% | 2.1% | Mild | No |
| 4 | Sugarcane | redrot (1).jpeg | Red Rot | Red Rot | 97.8% | 25.8% | Moderate | No |
| 5 | Sugarcane | mosaic (2).jpeg | Mosaic | Yellow Leaf | 97.4% | 91.5% | Severe | No |

## Observations

- Test 3 mein model ne powdery mildew ko "Healthy" bataya. Ye classifier ki limitation hai, aur isay future work mein likha jayega.
- Test 5 mein actual disease Mosaic hai, lekin model ne Yellow Leaf bataya. Ye bhi classifier ki limitation hai.