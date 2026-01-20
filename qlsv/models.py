from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class SinhVien(db.Model):
    __tablename__ = 'sinhvien'
    msv = db.Column(db.String(20), primary_key=True)
    hodem = db.Column(db.String(50), nullable=False)
    ten = db.Column(db.String(20), nullable=False)
    ngaysinh = db.Column(db.String(20))
    gioitinh = db.Column(db.String(10))
    malop = db.Column(db.String(20))

    def __repr__(self):
        return f'<SinhVien {self.msv}>'