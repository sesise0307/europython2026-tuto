import asyncio


class Client:
    def __init__(self, username, host, port):
        self.username = username
        self.host = host
        self.port = port

    async def read_loop(self, reader):
        """Asynchronous function that implements a read loop.

        In an infinite loop, reads lines from the server and prints them
        for the user.
        """
        while True:
            data = await reader.readline()
            print(f"Echo from the server: {data}")

    async def write_loop(self, writer):
        """Asynchronous function that implements a write loop.

        In an infinite loop, uses the built-in `input` to ask the user
        for input and writes it to the underlying writer stream.
        When writing the data, always prepends it with the username.
        For example, if the user writes 'Hello, world!', the client writes
        the message 'my_username: Hello, world!'.
        """
        while True:
            user_input = input()
            writer.write(f"{self.username}: {user_input}\n".encode(encoding="utf-8"))
            await writer.drain()


    async def run(self):
        """Runs the client.

        Opens a connection to the server, immediately sends a message with
        _only_ the username, and then schedules the coroutines
        `write_loop` and `read_loop` to run. Since they're infinite loops,
        that sets the client to run forever.
        """
        reader, writer = await asyncio.open_connection(self.host, self.port)
        writer.write(f"{self.username}\n".encode(encoding="utf-8"))
        await asyncio.gather(
                # self.read_loop(reader),
                self.write_loop(writer),
        )


async def main():
    client = Client("europython", "6.tcp.eu.ngrok.io", 17609)
    await client.run()


if __name__ == "__main__":
    asyncio.run(main())
