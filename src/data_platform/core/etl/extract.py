from data_platform.plugins.csv_plugin import CSVPlugin

def run_extract(config):
    if config["source"] == "csv":
        plugin = CSVPlugin()
        return plugin.extract(config["file_path"])