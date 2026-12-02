CLASE ?= _plantilla
DIRECTORIO := clases/$(CLASE)
SALIDA := build/$(CLASE)

.PHONY: presentacion
presentacion:
	mkdir -p "$(SALIDA)"
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir="$(SALIDA)" "$(DIRECTORIO)/presentacion.tex"
	cp "$(SALIDA)/presentacion.pdf" "$(DIRECTORIO)/presentacion.pdf"
