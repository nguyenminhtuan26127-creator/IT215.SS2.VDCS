"""
1. Input của bài toán là gì?
Không có input từ client — API không nhận path parameter, query parameter hay request body. Dữ liệu đầu vào là list students cố định trong server.
2. Output mong muốn là gì?
Một JSON object gồm 2 field:
json{
    "message": "Danh sách sinh viên đang học",
    "data": [ /* danh sách sinh viên active */ ]
}
Trường hợp rỗng:
json{
    "message": "Không có sinh viên đang học",
    "data": []
}
3. Điều kiện xác định sinh viên đang học?
student["status"] == "active"
Chỉ lọc đúng giá trị "active" — các giá trị "inactive", "pending" đều bị loại.
4. Các bước xử lý API GET /students/active
Client gọi GET /students/active
        ↓
FastAPI route vào get_active_students()
        ↓
Duyệt list students, lọc những student có status == "active"
        ↓
        ├── Có kết quả → message = "Danh sách sinh viên đang học"
        └── Rỗng      → message = "Không có sinh viên đang học"
        ↓
Return {"message": ..., "data": [...]}
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An",    "status": "active"},
    {"id": 2, "name": "Binh",  "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung",  "status": "pending"},
]

@app.get("/students/active")
def get_active_students():
    active_list = [s for s in students if s["status"] == "active"]

    if not active_list:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_list
    }