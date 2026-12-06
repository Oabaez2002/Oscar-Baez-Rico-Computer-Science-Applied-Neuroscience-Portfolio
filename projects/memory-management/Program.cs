// Oscar A. Baez Rico — Undergraduate Computer Science coursework
// Original implementation; comments and formatting condensed for publication.
using System;
using System.ComponentModel.Design;
using System.Reflection;
using System.Runtime.ConstrainedExecution;
using System.Runtime.InteropServices;
using System.Security.Cryptography.X509Certificates;
using System.Threading;
using System.Xml.Linq;
using static System.Runtime.InteropServices.JavaScript.JSType;
namespace ProgramaManejoDeMemoria
{
    public class Matriz
    {
        private int[,] matriz;
        private const int filaLargo = 10;
        private const int columnaLargo = 10;
        public void IniciarMatriz()
        {
            matriz = new int[filaLargo, columnaLargo];
            Random numerosAleatorios = new Random();
            for (int f = 0; f < filaLargo; f++)
            {
                for (int c = 0; c < columnaLargo; c++)
                {
                    matriz[f, c] = numerosAleatorios.Next(1, 101);
                }
            }
        }
        public int BuscarValorMatriz(int f, int c)
        {
            int valor = matriz[f, c];
            return valor ;
        }
        public void ImprimirMatriz()
        {
            int elementoLargo = 0;
            for (int f = 0; f < filaLargo; f++)
            {
                for (int c = 0; c < columnaLargo; c++)
                {
                    string elemento = matriz[f, c].ToString();
                    if (elemento.Length > elementoLargo)
                    {
                        elementoLargo = elemento.Length;
                    }
                }
            }
            for (int f = 0; f < filaLargo; f++)
            {
                for (int c = 0; c < columnaLargo; c++)
                {
                    string elemento = matriz[f, c].ToString();
                    int espacio = elementoLargo - elemento.Length;
                    Console.SetCursorPosition(12+c*(elementoLargo+1), 12+f);
                    Console.Write(matriz[f, c]);
                    for (int i = 0; i < espacio; i++)
                    {
                        Console.Write(" ");
                    }
                    Thread.Sleep(10);
                }
                Console.WriteLine();
            }
        }
        public void SustituirMatriz(int fila, int columna, int num)
        {
            matriz[fila,columna] = num;
        }
        public int filaTamaño ()
        {
            return filaLargo;
        }
        public int columnaTamaño()
        {
            return columnaLargo;
        }
    }
    public class Vector:Matriz
    {
        private int[] vector;
        private const int miLargo = 100;
        private bool datosMovidos = false;
        public void IniciarVector()
        {
            vector = new int[miLargo];
            Random numerosAleatorios = new Random();
            for (int i = 0; i < miLargo; i++)
            {
                vector[i] = numerosAleatorios.Next(1, 101);
            }
        }
        public int BuscarValorVector(int pos)
        {
            int valor = vector[pos];
            return valor;
        }
        public void SustituirVector(int pos, int num)
        {
            vector[pos] = num;
        }
        public void ImprimirVector()
        {
            for (int i = 0; i < miLargo; i++)
            {
                Console.Write(vector[i] + " ");
                Thread.Sleep(10);
                if ((i + 1) % 40 == 0)
                {
                    Console.WriteLine();
                }
            }
        }
        public int TamañoMemoria ()
        {
            return miLargo;
        }
        public void CopiarMatrizVector(Matriz matrizOriginal, Vector matrizMemoria)
        {
            vector = new int[matrizMemoria.TamañoMemoria()];
            for (int f = 0; f < matrizOriginal.filaTamaño(); f++)
            {
                for (int c = 0; c < matrizOriginal.columnaTamaño(); c++)
                {
                    int NumeroDeColumnas = matrizOriginal.columnaTamaño();
                    int elementoEnMemoria = matrizOriginal.BuscarValorMatriz(f, c);
                    int posicionEnMemoria = f * NumeroDeColumnas + c;
                    matrizMemoria.SustituirVector(posicionEnMemoria, elementoEnMemoria);
                }
            }
        }
        public void IntercambioDatos(Vector vector, Matriz matriz)
        {
            if (!datosMovidos)
            {
                datosMovidos = true;
                vector.SustituirVectorMatriz(vector, matriz);
                vector.SustituirMatrizVector(vector,matriz);
                Console.WriteLine("Datos Intercambiados");
            }
            else
            {
                datosMovidos = false;
                Console.WriteLine("Datos restaurados a sus estructuras originales");
            }
        }
        public void SustituirVectorMatriz ( Vector vector,Matriz matriz )
        {
            vector.CopiarMatrizVector(matriz,vector);
            Console.WriteLine("Datos de la matriz sustituyeron al Vector");
        }
        public void SustituirMatrizVector (Vector vector,Matriz matriz)
        {
            int datosMatriz = 0;
            for (int f = 0; f < matriz.filaTamaño(); f++)
            {
                for (int c = 0; c < matriz.columnaTamaño(); c++)
                {
                    if (datosMatriz < miLargo)
                    {
                        int elemento = vector.BuscarValorVector(datosMatriz);
                        matriz.SustituirMatriz(f,c,elemento);
                        datosMatriz++;
                    }
                }
            }
            Console.WriteLine("Datos del vector sustituyeron a la Matriz");
        }
    }
}
class Progama
{
    static void Main()
    {
        ProgramaManejoDeMemoria.Matriz matriz = new ProgramaManejoDeMemoria.Matriz();
        ProgramaManejoDeMemoria.Vector vector = new ProgramaManejoDeMemoria.Vector();
        string opcion = " ";
        do
        {
            Console.SetCursorPosition(1, 1);
            Console.WriteLine("                                   ");
            Console.WriteLine("          Menu de Opciones:        ");
            Console.WriteLine("                                    ");
            Console.WriteLine("1. Crear e inicializar  matriz y copiar al vector");
            Console.WriteLine("2. Imprimir Matriz con formato e imprimir Vector con formato");
            Console.WriteLine("3. Acceder ( e imprimir) un elemento particular de la matriz y su equivalente en el vector ");
            Console.WriteLine("4. Acceder (y sustituir) un elemento particular de la matriz y su equivalente en el vector ");
            Console.WriteLine("0. Salir del Programa");
            Console.WriteLine("                      ");
            Console.Write("Entrar un numero ( 1,2,3,4 o 0) para ejecutar la opciones en el menu: ");
            opcion = Console.ReadLine();
            switch (opcion)
            {
                case "1":
                Console.WriteLine("                                ");
                Console.WriteLine("Creando e inicializando la Matriz");
                matriz.IniciarMatriz();
                Console.WriteLine("Copiando Contenido de la Matriz al Vector");
                vector.CopiarMatrizVector(matriz,vector);
                break;
                case "2":
                Console.WriteLine("        ");
                Console.WriteLine("Matriz: ");
                matriz.ImprimirMatriz();
                Console.WriteLine("Vector: ");
                Console.WriteLine("         ");
                vector.ImprimirVector();
                Console.WriteLine("        ");
                break;
                case "3":
                string fila;
                string columna;
                int f;
                int c;
                Console.WriteLine("                      ");
                Console.WriteLine("Escoja las posiciones para imprimir el elemento de la matriz y su equivalente en el vector: ");
                Console.Write("Fila: ");
                fila = Console.ReadLine();
                Console.Write("Columna: ");
                columna = Console.ReadLine();
                while (true)
                {
                    if (int.TryParse(fila, out f) && int.TryParse(columna, out c))
                    {
                        if (f >= 0 && f < 10 && c >= 0 && c < 10)
                        {
                            int NumeroDeColumnas = 10;
                            int posicionMemoria = f * NumeroDeColumnas + c;
                            int valorMatriz = matriz.BuscarValorMatriz(f, c);
                            int valorVector = vector.BuscarValorVector(posicionMemoria);
                            Console.WriteLine($"Elemento de la matriz en la posición [{f}, {c}]: {valorMatriz}");
                            Console.WriteLine($"Elemento del vector en la posición [{posicionMemoria}]: {valorVector}");
                            break;
                        }
                        else
                        {
                            Console.WriteLine("ERROR: Las posiciones son mas grade que el largo de la matriz ( Estan fuera del rango) ");
                        }
                    }
                    else
                    {
                        Console.WriteLine("ERROR: Posiciones Invalidas");
                    }
                    break;
                }
                break;
                case "4":
                string fila2;
                string columna2;
                string elemento;
                int fs;
                int cs;
                int e;
                Console.WriteLine("                      ");
                Console.WriteLine("Escoja las posiciones para sustituir y el elemento en la matriz : ");
                Console.Write("Fila: ");
                fila2 = Console.ReadLine();
                Console.Write("Columna: ");
                columna2 = Console.ReadLine();
                Console.Write("Elemento: ");
                elemento = Console.ReadLine();
                while (true)
                {
                    if (int.TryParse(elemento, out e) && int.TryParse(fila2,out fs ) && int.TryParse(columna2,out cs))
                    {
                        if (fs >= 0 && fs < 10 && cs >= 0 && cs < 10)
                        {
                            int NumeroDeColumnas = 10;
                            int posicionMemoria = fs * NumeroDeColumnas + cs;
                            matriz.SustituirMatriz(fs, cs, e);
                            vector.SustituirVector(posicionMemoria, e);
                            break;
                        }
                        else
                        {
                            Console.WriteLine("ERROR: Las posiciones son mas grade que el largo de la matriz ( Estan fuera del rango) ");
                        }
                    }
                    else
                    {
                        Console.WriteLine("ERROR: Posiciones o Elemento Invalido");
                    }
                    break;
                }
                break;
                case "0":
                Console.WriteLine("Saliendo del Programa...");
                break;
                default:
                Console.WriteLine("ERROR: Esa opcion no existe");
                break;
            }
            if (opcion != "0")
            {
                Console.WriteLine("  ");
                Console.WriteLine("Presione una llave en su teclado para continuar el programa o escoger otra opcion ");
                Console.BufferHeight = Console.WindowHeight;
                Console.BufferWidth = Console.WindowWidth;
                Console.ReadKey();
                Console.SetCursorPosition(12, 12);
                Console.CursorSize = 100;
                Console.CursorVisible = false ;
                Thread.Sleep(10);
                Console.Clear();
                Console.CursorSize = 100;
                Console.CursorVisible = true;
                Console.SetCursorPosition(12,12);
            }
        } while (opcion != "0");
    }
}
