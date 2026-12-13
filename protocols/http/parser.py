class HTTPRequestParser:
    def parse(self, request):
        # Simulate parsing
        lines = request.splitlines()
        method, path, _ = lines[0].split()
        return {'method': method, 'path': path}