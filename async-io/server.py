import asyncio


class Server:
    def __init__(self, host, port):
        self.host = host
        self.port = port

    async def connection_callback(self, reader, writer):
        """Implements an echo server.

        Contains an infinite loop that reads data from the reader
        and sends it back to the writer.
        """
        print("Connection made!")

        while True:
            data = await reader.readline()
            print(f"Got {data = }. Sending back.")
            writer.write(data)
            await writer.drain()
            if not data:
                print("Connection closed!")
                break

    async def run(self):
        """Creates and runs the `asyncio` server.

        Initialises an `asyncio` server with the attributes passed earlier
        and then uses the method `server_forever` to listen for connections.
        """
        server = await asyncio.start_server(self.connection_callback, self.host, self.port)
        await server.serve_forever()

async def main():
    server = Server("localhost", 7342)
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
