show_cases:
	conda run -n chromium-145 pytest --collect-only

run_tests:
	conda run -n chromium-145 pytest