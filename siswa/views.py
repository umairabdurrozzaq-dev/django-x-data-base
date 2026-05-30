from django.shortcuts import render, redirect
from django.db import connection
from django.http import HttpResponse
from django.utils.html import escape

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def dictfetchone(cursor):
    """Mengubah satu hasil query menjadi dictionary."""
    columns = [col[0] for col in cursor.description]
    row = cursor.fetchone()

    if row is None:
        return None

    return dict(zip(columns, row))


def siswa_list(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
            FROM siswa
            ORDER BY id ASC
        """)
        data_siswa = dictfetchall(cursor)



    #  return HttpResponse(html)
    return render(request, 'list.html', {
        'keyword': 'DATA SISWA',
        'data': data_siswa
    })

def siswa_detail(request, id):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT * FROM siswa
            WHERE id = %s
            """,
            [id]
        )
        siswa = dictfetchone(cursor)    

    return render(request, 'detail.html', {
        'siswa': siswa,
    })

def siswa_create(request):

    if request.method == 'POST':
        nama = request.POST.get('nama')
        umur = request.POST.get('umur')
        tgl_lahir = request.POST.get('tgl_lahir')
        status_hadir = request.POST.get('status_hadir')
        nilai_akhir = request.POST.get('nilai_akhir')

        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO siswa 
                (nama, umur, tgl_lahir, status_hadir, nilai_akhir)
                VALUES (%s, %s, %s, %s, %s)
                """,
                [nama, umur, tgl_lahir, status_hadir, nilai_akhir]
            )

        return redirect('siswa_list')

    return render(request, 'form.html')


def siswa_edit(request, id):

    if request.method == "POST":
        id_baru = request.POST.get("id_baru")
        nama = request.POST.get("nama")
        umur = request.POST.get("umur")
        tgl_lahir = request.POST.get("tgl_lahir")
        status_hadir = request.POST.get("status_hadir")
        nilai_akhir = request.POST.get("nilai_akhir")

        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE siswa
                SET
                    id=%s,
                    nama=%s,
                    umur=%s,
                    tgl_lahir=%s,
                    status_hadir=%s,
                    nilai_akhir=%s
                WHERE id=%s
                """,
                [
                    id_baru,
                    nama,
                    umur,
                    tgl_lahir,
                    status_hadir,
                    nilai_akhir,
                    id
                ]
            )

        return redirect("siswa_list")

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM siswa WHERE id=%s",
            [id]
        )

        siswa = dictfetchone(cursor)

    return render(
        request,
        "edit.html",
        {
            "siswa": siswa
        }
    )

def siswa_delete(request, id):

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM siswa WHERE id = %s",
            [id]
        )

        row = cursor.fetchone()

    siswa = {
        'id': row[0],
        'nama': row[1],
        'umur': row[2],
    }

    if request.method == 'POST':

        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM siswa WHERE id = %s",
                [id]
            )

        return redirect('siswa_list')

    return render(request, 'delete.html', {'siswa': siswa})