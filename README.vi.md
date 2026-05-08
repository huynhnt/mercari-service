# Mercari API Service

*[English version](README.md)*

Đây là một service FastAPI gọn nhẹ hoạt động như một lớp giao tiếp (wrapper) cho thư viện `mercapi`. Service cung cấp giao diện HTTP đơn giản để tương tác với Mercari Japan, cho phép bạn kiểm tra trạng thái của các mặt hàng cụ thể và tìm kiếm sản phẩm theo từ khóa.

## Tính năng

*   **Kiểm tra Trạng thái Mặt hàng (`POST /item`)**: Lấy trạng thái hiện tại (ví dụ: đang bán, đã bán hết) của nhiều mặt hàng trên Mercari cùng lúc bằng cách cung cấp danh sách các đường dẫn (URL).
*   **Tìm kiếm Mặt hàng (`GET /search`)**: Tìm kiếm sản phẩm trên Mercari bằng từ khóa, hỗ trợ bộ lọc tùy chọn để chỉ hiển thị các mặt hàng hiện đang được bán.
*   **Dockerized**: Đã được đóng gói bằng Docker để dễ dàng phát triển và triển khai lên môi trường Production.

## Yêu cầu

*   Docker
*   Docker Compose

## Chạy Ứng dụng

### Chế độ Development (Phát triển)

Để chạy service trên máy cá nhân cho mục đích phát triển (hỗ trợ hot-reloading thông qua volume mapping):

```bash
docker-compose up -d --build
```

API sẽ có thể truy cập tại `http://localhost:8080`.

### Chế độ Production (Sản xuất)

Để chạy service trong môi trường Production sử dụng image đã được build sẵn:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

*(Lưu ý: File docker-compose cho Production yêu cầu một network bên ngoài (external network) có tên là `shared-network`. Bạn có thể phải tạo nó trước bằng lệnh `docker network create shared-network`)*.

## Tài liệu API (API Documentation)

Sau khi ứng dụng đang chạy, bạn có thể truy cập tài liệu API tương tác được tạo tự động (Swagger UI) tại:
*   **http://localhost:8080/docs**

### Các Endpoints

#### 1. Kiểm tra Trạng thái Mặt hàng (Check Item Status)
*   **URL:** `/item`
*   **Method:** `POST`
*   **Mô tả:** Lấy trạng thái của một danh sách các mặt hàng.

**Ví dụ Request Body:**
```json
[
  {
    "url": "https://jp.mercari.com/item/m1234567890",
    "row_number": 1,
    "item": "T-shirt",
    "facebook": "user_facebook_link"
  }
]
```

**Ví dụ Response:**
```json
[
  {
    "url": "https://jp.mercari.com/item/m1234567890",
    "row_number": 1,
    "item": "T-shirt",
    "facebook": "user_facebook_link",
    "status": "ITEM_STATUS_ON_SALE"
  }
]
```

#### 2. Tìm kiếm Mặt hàng (Search Items)
*   **URL:** `/search`
*   **Method:** `GET`
*   **Mô tả:** Tìm kiếm sản phẩm dựa trên chuỗi truy vấn (query).

**Query Parameters (Tham số truy vấn):**
*   `query` (chuỗi, bắt buộc): Từ khóa tìm kiếm.
*   `on_sale` (boolean, tùy chọn, mặc định: `false`): Nếu là `true`, sẽ lọc kết quả và chỉ trả về những sản phẩm đang được bán.

**Ví dụ Request:**
```
GET /search?query=pokemon&on_sale=true
```

**Ví dụ Response:**
```json
{
  "num_found": 150,
  "items": [
    {
      "name": "Pokemon Card Pikachu",
      "price": "1500",
      "url": "https://jp.mercari.com/item/m0987654321"
    }
  ]
}
```

## Công nghệ sử dụng (Tech Stack)
*   [FastAPI](https://fastapi.tiangolo.com/) - Web framework
*   [Pydantic](https://docs.pydantic.dev/) - Validation dữ liệu
*   [Mercapi](https://github.com/marcin-chwedczuk/mercapi) - Unofficial Mercari Japan API wrapper
*   [Uvicorn](https://www.uvicorn.org/) - ASGI web server
