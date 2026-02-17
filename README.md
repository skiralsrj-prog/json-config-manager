# config-manager

Simple JSON configuration file manager with dot-notation access,
deep merge, and diff support.

## Usage

### As library

```python
from config_manager import ConfigManager

cfg = ConfigManager('settings.json')
cfg.set('database.host', 'localhost')
print(cfg.get('database.host'))
```

### CLI

```bash
python cli.py config.json get database.host
python cli.py config.json set app.debug true
python cli.py config.json merge override.json
python cli.py config.json diff production.json
```
