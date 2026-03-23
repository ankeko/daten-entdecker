.PHONY: uv-install uv-add uv-remove lint gradio streamlit

# Alle Pakete aus pyproject.toml installieren
uv-install:
	uv sync

# Neues Paket hinzufügen und installieren: make add pkg=<paketname>
# Beispiel: make add pkg=seaborn
uv-add:
ifndef pkg
	$(error Paketname fehlt – Beispiel: make uv-add pkg=seaborn)
endif
	uv add $(pkg)
	uv sync

# Nicht genutztes Paket entfernen: make uv-remove pkg=<paketname>
# Beispiel: make add pkg=seaborn
uv-remove:
ifndef pkg
	$(error Paketname fehlt – Beispiel: make uv-remove pkg=seaborn)
endif
	uv remove $(pkg)
	uv sync

# Gradio-Dashboard starten (lädt automatisch neu bei Änderungen)
gradio:
	uv run gradio app_gradio.py

# Streamlit-Dashboard starten (lädt automatisch neu bei Änderungen)
streamlit:
	uv run streamlit run app_streamlit.py

# Code auf Fehler und Formatierung prüfen
lint:
	uv run ruff check .
	uv run ruff format --check .
