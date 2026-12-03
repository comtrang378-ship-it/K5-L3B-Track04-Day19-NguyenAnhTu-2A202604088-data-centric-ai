# Bonus — Đêm giả có thay được đêm thật không?

Đã huấn luyện C trên D19-v1 cộng 60 ảnh ban ngày được làm tối (`lam_toi`), giữ nhãn của ảnh cha và chỉ thêm vào train. Trên cùng test niêm phong, kết quả là:

| Mô hình | mAP50 toàn test | mAP50 lát tối | Recall người lát tối |
|---|---:|---:|---:|
| A · D19-v1 | 0,287 | 0,271 | 0,270 |
| B · D19-v2 | 0,302 | 0,303 | 0,272 |
| C · v1 + đêm giả | 0,294 | 0,287 | 0,303 |

C tăng recall người lát tối thêm 0,033 so với A, nhưng mAP50 toàn test thấp hơn B 0,008; kết quả gợi ý ảnh tổng hợp có ích cho recall người trong lát tối ở lượt chạy này, nhưng không thay thế được ảnh đêm thật. Ảnh làm tối giữ bố cục và vật thể ban ngày, trong khi đêm thật có vùng sáng cục bộ từ đèn, lóa, bóng sâu, nhiễu và đối tượng chỉ hiện một phần; đó là khoảng cách miền. Đây là một seed và chỉ 10 phiên tối có người, nên cần thêm phiên tối độc lập và lặp nhiều seed trước khi khái quát kết luận.
