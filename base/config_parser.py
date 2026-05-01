import configparser
from types import SimpleNamespace


def parse_config_with_env(config_path):
    config = configparser.ConfigParser()
    config.read(config_path, encoding='utf-8')
    result = SimpleNamespace()
    for section in config.sections():
        section_ns = SimpleNamespace()
        for key in config[section]:
            setattr(section_ns, key, config[section][key])
        setattr(result, section, section_ns)
    return result

# 使用
config_data = parse_config_with_env('config1.ini')
print(config_data.redis.host)



