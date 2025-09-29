from flask import Flask, render_template, request, redirect, url_for

# Nói cho Flask biết thư mục chứa HTML là "htmltem"
app = Flask(__name__, template_folder="htmltem")


# Lưu tạm user trong bộ nhớ (chưa dùng DB)
users = {}

@app.route("/")
def home():
    return redirect(url_for("register"))

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form["username"].strip()
        email = request.form["email"].strip()
        password = request.form["password"]
        confirm = request.form["confirm"]

        # Kiểm tra điều kiện
        if not username or not email or not password:
            error = "Không được để trống các trường!"
        elif username in users:
            error = "Tên tài khoản đã tồn tại!"
        elif "@" not in email or "." not in email:
            error = "Email không hợp lệ!"
        elif len(password) < 6:
            error = "Mật khẩu phải >= 6 ký tự!"
        elif password != confirm:
            error = "Mật khẩu nhập lại không khớp!"
        else:
            users[username] = {"email": email, "password": password}
            return redirect(url_for("login"))

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        if username not in users:
            error = "Tài khoản không tồn tại!"
        elif users[username]["password"] != password:
            error = "Sai mật khẩu!"
        else:
            return f"Xin chào {username}, bạn đã đăng nhập thành công!"

    return render_template("login.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)
