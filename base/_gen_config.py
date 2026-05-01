import configparser

def parse_config_with_env(config_path,out_path='config_gen.py'):
    config = configparser.ConfigParser()
    config.read(config_path, encoding='utf-8')
    # 生成配置类代码
    class_code = []
    for section in config.sections():
        class_code.append(f'class {section.upper()}:')
        for key in config[section]:
            value = config[section][key]
            class_code.append(f'    {key.upper()} = "{value}"')
        class_code.append('')

    # 写入临时文件
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(class_code))


# 使用
config_data = parse_config_with_env('config1.ini')
