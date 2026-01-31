from shapes import square, rectangle, triangle, trapezoid, circle
from transforms import scale, rotate, reflect
from canvas import Canvas
import matplotlib.pyplot as plt

def main():
    canvas = Canvas()
    plt.ion()
    plt.show()

    while True:
        print("""
--- Menu Menggambar & Transformasi Bentuk ---
1. Menggambar Bujursangkar (Square)
2. Menggambar Segitiga (Triangle)
3. Menggambar Persegi Panjang (Rectangle)
4. Menggambar Lingkaran (Circle)
5. Menggambar Trapesium (Trapezoid)
---
6. Terapkan Penskalaan (Scale)
7. Terapkan Pencerminan (Reflect)
8. Terapkan Rotasi (Rotate)
---
9. Hapus Semua Bentuk (Clear All Shapes)
10. Keluar (Exit)
""")

        choice = input("Pilih menu (1-10): ")

        try:
            if choice == '1':
                canvas.add(square())
            elif choice == '2':
                canvas.add(triangle())
            elif choice == '3':
                canvas.add(rectangle())
            elif choice == '4':
                canvas.add(circle())
            elif choice == '5':
                canvas.add(trapezoid())
            
            elif choice == '6':
                sx = float(input("Masukkan faktor skala X: "))
                sy = float(input("Masukkan faktor skala Y: "))
                for s in canvas.shapes:
                    s.transform(scale(sx, sy))
                canvas.render()

            elif choice == '7':
                axis = input("Cerminkan terhadap sumbu apa? (x/y): ").lower()
                for s in canvas.shapes:
                    s.transform(reflect(axis=axis))
                canvas.render()

            elif choice == '8':
                angle = float(input("Masukkan sudut rotasi (derajat): "))
                for s in canvas.shapes:
                    s.transform(rotate(angle))
                canvas.render()

            elif choice == '9':
                canvas.clear()
                print("Canvas dibersihkan.")

            elif choice == '10':
                print("Terima kasih! Keluar dari program...")
                break
            else:
                print("Pilihan tidak valid, coba lagi.")
        
        except ValueError:
            print("Kesalahan: Harap masukkan angka yang valid untuk transformasi!")

    plt.ioff()
    plt.close()

if __name__ == "__main__":
    main()