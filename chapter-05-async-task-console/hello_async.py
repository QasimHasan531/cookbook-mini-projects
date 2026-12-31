"""The "Hello, world!" example of the async and await keywords."""
import asyncio


async def func():
    # Time-consuming work would go here
    return "Hello, world!"


async def main():
    print(await func())


if __name__ == "__main__":
    asyncio.run(main())
