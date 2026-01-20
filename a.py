import os
from selenium import webdriver
from selenium.webdriver.edge import service
import time



class autoplay():
    def __init__(self):
        edge_driver_path=os.path.join(os.getcwd(),'msedgedriver.exe')
        edge_service=service(edge_driver_path)
        self.driver=webdriver.Edge(service=edge_service)
        self.id='13505311566'
        self.pwd='Cxyzdqs123'
        self.url='baidu.com'
        
    def work(self):
        self.driver.get(self.url)
        time.sleep(2)

if __name__=='__main__':
    auto_play=autoplay()
    autoplay.work()