from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, SinhVien

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sinhvien.db'
app.config['SECRET_KEY'] = 'mysecretkey'
db.init_app(app)

# Tạo database ban đầu
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    danh_sach = SinhVien.query.all()
    return render_template('index.html', sinhviens=danh_sach)

# 1. Thêm sinh viên
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        new_sv = SinhVien(
            msv=request.form['msv'],
            hodem=request.form['hodem'],
            ten=request.form['ten'],
            ngaysinh=request.form['ngaysinh'],
            gioitinh=request.form['gioitinh'],
            malop=request.form['malop']
        )
        db.session.add(new_sv)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add.html')

# 2. Sửa sinh viên
@app.route('/edit/<msv>', methods=['GET', 'POST'])
def edit_student(msv):
    sv = SinhVien.query.get_or_404(msv)
    if request.method == 'POST':
        sv.hodem = request.form['hodem']
        sv.ten = request.form['ten']
        sv.ngaysinh = request.form['ngaysinh']
        sv.gioitinh = request.form['gioitinh']
        sv.malop = request.form['malop']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit.html', sv=sv)

# 3. Xóa sinh viên

@app.route('/delete/<msv>')
def delete_student(msv):
    # Tìm sinh viên dựa trên mã sinh viên (msv)
    sv = SinhVien.query.get_or_404(msv)
    try:
        db.session.delete(sv) # Lệnh xóa khỏi session
        db.session.commit()   # Xác nhận xóa trong Database
        return redirect(url_for('index'))
    except:
        return "Có lỗi xảy ra khi xóa sinh viên này."

if __name__ == '__main__':
    app.run(debug=True)