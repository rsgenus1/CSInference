# C07 · Qué cubre un intervalo de confianza

## Resumen

Antes de medir se elige una regla para calcular los extremos del intervalo. En repeticiones del diseño, el parámetro permanece fijo y cambian los extremos. La elección del procedimiento depende de qué se estima: una media, una probabilidad o una varianza. La cobertura puede ser exacta o aproximada según el modelo y el método.

$$
\Pr_\theta\{L(X)\leq\theta\leq U(X)\}=1-\alpha\quad\text{(procedimiento de cobertura exacta).}
$$

## Preguntas para conducir la clase

**¿Qué significa 95 % una vez observado el intervalo?** Es la frecuencia de cobertura a largo plazo del procedimiento bajo sus supuestos. Un intervalo concreto ya tiene extremos fijos; puede contener o dejar fuera el valor real.

**¿Por qué el intervalo de la media puede ser estrecho si las solicitudes varían mucho?** El error estándar de la media disminuye como $1/\sqrt n$ bajo independencia. Predecir una solicitud individual exige incorporar también la dispersión de nuevas observaciones.

**¿Qué revela cero fallos?** La estimación puntual es cero. Una muestra finita aún es compatible con tasas positivas. Un intervalo que se colapsa en $[0,0]$ por sustituir $\hat p=0$ en un error estándar normal resulta engañoso.

## Tres ejercicios resueltos

### 1. Tiempo medio de arranque

En 16 arranques normales independientes se obtiene $\bar x=32$ s y $s=4$ s. Construya el intervalo bilateral del 95 % para $\mu$. Use $t_{0,975;15}=2{,}131$.

**Solución.** El error estándar estimado es $4/\sqrt{16}=1$ s. Los extremos son $32\pm2{,}131=[29{,}87;\,34{,}13]$ s. El parámetro es el tiempo medio de arranque bajo estas condiciones.

*Referencia del método:* § 9.4, pp. 269–276.

### 2. Dos fallos en cincuenta consultas

Para 50 consultas Bernoulli independientes con dos fallos, obtenga el intervalo de Wilson del 95 % con $z=1{,}96$.

**Solución.** Con $\hat p=0{,}04$ y $d=1+z^2/50$, el centro es $(\hat p+z^2/100)/d=0{,}0728$. El semiancho es $(z/d)\sqrt{\hat p(1-\hat p)/50+z^2/(4\cdot50^2)}=0{,}0618$. El intervalo aproximado es $[0{,}0110;\,0{,}1346]$.

*Referencia del método:* § 9.10, ejemplo 9.14, p. 297.

### 3. Variabilidad del reloj

Ocho mediciones normales independientes dan $s^2=16$ ms². Use los cuantiles izquierdos $1{,}690$ y $16{,}013$ de $\chi^2_7$ para un intervalo del 95 % de $\sigma$ en ms.

**Solución.** Primero se estima la varianza: $[7(16)/16{,}013,\;7(16)/1{,}690]=[6{,}99;\,66{,}27]$ ms². La raíz es creciente; al tomarla en ambos extremos resulta $[2{,}64;\,8{,}14]$ ms.

*Referencia del método:* § 9.12, ejemplo 9.18, p. 304.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.
