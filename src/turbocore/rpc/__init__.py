from . import legacymethods
from .server import application, start_rpc_server

__all__ = [
    'application',
    'start_rpc_server',
]

if __name__ == '__main__':
    start_rpc_server()
