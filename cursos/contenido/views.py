from django.shortcuts import render, HttpResponse

menu="""
<a href="/">Home</a>
<a href="/cursos">Cursos</a>
<a href="/contacto">Contacto</a>
"""

# Create your views here.
def principal(request):
    contenido="<h1>Bienvenidos<h1/>"
    return HttpResponse(menu + contenido)

def cursos(request):
    contenido="""<h2>Cursos<h2/>
    <select>
    <option value="BD">Base de Datos</option>
    <option value="Programacion">Programacion</option>
    <option value="Desarrollo de APP">D. APP</option>
    <select/>
    """
    return HttpResponse(menu + contenido)


def contacto(request):
    contenido="""<h2>Formulario de Contacto<h2/>
    <p>Nombre:<input type="text" name="nombre"</p>
    <p>Correo Electronico:<input type="text" name="correo"</p>
    <p>Curso:
    <select>
    <option value="BD">Base de Datos</option>
    <option value="Programacion">Programacion</option>
    <option value="Desarrollo de APP">D. APP</option>
    <select/>
    <p/>
    <p>Comentarios:</p><p><textarea cols="50" rows="10"></textarea></p>
    <p><input type="Button" name="enviar" value="Enviar"/></p>
    """
    return HttpResponse(menu + contenido)

