import os
import socket
from typing import Any
import threading


class SimPyrusEngine:
    def __init__(self,target_ip: str, port: int):
        self.target_ip = target_ip
        self.port = port
        
    def _save(self, dst_path:str, content:Any):
        with open(dst_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    def _send(self, filename:str, content:Any):
        '''
        Send notes to another ip/machine
        
        Args:
            filename (str): filename for a file
            content (Any): file content
        '''
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(1)
                s.connect((self.target_ip, self.port))
                data = f'{filename}|{content}'.encode('utf-8')
                s.sendall(data)
                return True
        except:
            return False