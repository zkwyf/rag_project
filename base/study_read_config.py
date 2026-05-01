import configparser

config = configparser.ConfigParser()
config.read('config1.ini')

mysql_port = config['mysql']['port']
mysql_host = config['mysql']['host']
mysql_user = config['mysql']['user']
mysql_password = config['mysql']['password']
