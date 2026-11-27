# Pruebas públicas de la PR3

```bash
pip install pytest
python3 -m pytest PR3/pruebas -q
```

Comprueban el contrato (permutaciones válidas, presupuesto respetado, uso del
`Evaluador`, cruce 2PCX bien hecho, comprobado también con el ejemplo del tema 8) y la calidad mínima: alcanzar el óptimo
conocido de `PR3-M-08p` y `PR3-M-10p`, y batir al azar con el mismo
presupuesto. **Pasarlas es el mínimo, no la nota**: en la corrección se añaden
otras sobre las instancias grandes.
