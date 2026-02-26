#Referenciar las clases
from clases.alumnos import Alumno
from clases.profesores import Profesor
from clases.exalumnos import Exalumno

def main():
    #Crear objeto de las clases
    #al = Alumno()
    #Llamadas a los métodos
    #al.leerDatosPersona()
    #al.leerDatosAlumno()
    #al.mostrarDatosPersona()
    #al.mostrarDatosAlumno()
    
    #prof = Profesor()
    
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    
    #Crear objeto de la clase Exalumno
    exa = Exalumno()
    exa.leerDatosPersona()
    exa.leerDatosAlumno()
    exa.leerDatosProfesor()
    exa.leerDatosExalumno()
    print("******************************")
    exa.mostrarDatosPersona()
    exa.mostrarDatosAlumno()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosExalumno()

if __name__ == "__main__":
    main()