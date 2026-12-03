CLASE ?= _plantilla
DIRECTORIO := clases/$(CLASE)
SALIDA := build/$(CLASE)

TEMA_C01 := diseno-de-muestreo
TEMA_C02 := distribuciones-muestrales
TEMA_C03 := muestras-normales-pequenas
TEMA_C04 := cocientes-de-varianzas
TEMA_C05 := propiedades-de-los-estimadores
TEMA_C06 := momentos-y-maxima-verosimilitud
TEMA_C07 := intervalos-para-una-poblacion
TEMA_C08 := intervalos-para-diferencias
TEMA_C09 := contrastes-y-valor-p
TEMA_C10 := potencia-y-tamano-muestral
TEMA_C11 := contrastes-de-medias-y-varianzas
TEMA_C12 := contrastes-para-proporciones

# Las clases del semestre se publican con nombres reconocibles al descargar.
TEMA := $(TEMA_$(CLASE))
PDF := $(if $(TEMA),material-docente/presentaciones/$(CLASE)-$(TEMA).pdf,$(DIRECTORIO)/presentacion.pdf)

.PHONY: presentacion apuntes vistas-previas
presentacion:
	mkdir -p "$(SALIDA)"
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir="$(SALIDA)" "$(DIRECTORIO)/presentacion.tex"
	cp "$(SALIDA)/presentacion.pdf" "$(PDF)"

apuntes:
	mkdir -p build/notas-docentes
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build/notas-docentes curso/notas-docentes/Notas-docentes.tex
	cp build/notas-docentes/Notas-docentes.pdf material-docente/Apuntes-en-pocas-palabras.pdf

vistas-previas:
	pdftoppm -f 7 -l 7 -scale-to 960 -singlefile -png material-docente/presentaciones/C01-$(TEMA_C01).pdf recursos/vistas-previas/C01-muestra
	pdftoppm -f 4 -l 4 -scale-to 960 -singlefile -png material-docente/presentaciones/C07-$(TEMA_C07).pdf recursos/vistas-previas/C07-cobertura

GUIAS_TEX := $(wildcard guias/G*.tex)
GUIAS_PDF := $(patsubst guias/%.tex,material-docente/guias/%.pdf,$(GUIAS_TEX))

.PHONY: guias
guias: $(GUIAS_PDF)

material-docente/guias/%.pdf: guias/%.tex guias/estilo.tex
	mkdir -p "build/guias/$*" material-docente/guias
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir="build/guias/$*" "$<"
	cp "build/guias/$*/$*.pdf" "$@"
