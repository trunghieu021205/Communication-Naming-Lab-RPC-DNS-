# Communication and Naming Lab: RPC and DNS

## Thông tin sinh viên

- Họ và tên: Nguyễn Trung Hiếu
- MSSV: N23DCCN088

## Mục tiêu

Mô phỏng truy vấn bản ghi DNS A, NS, CNAME và lời gọi RPC qua TCP bằng thông điệp JSON có phân tách dòng.

## Công nghệ

- Python 3.10 trở lên
- TCP sockets và JSON (thư viện chuẩn)

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Chạy

```powershell
python lab.py
```

Chương trình in trace phân giải DNS và gọi RPC `add` tại cổng TCP `5002`.

## Kiểm thử

```powershell
python -m pytest -q
```
