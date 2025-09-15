import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from core.configs import settings

async def create_tables():

    engine = create_async_engine(settings.DB_URL, echo=True)
    
    async with engine.begin() as conn:
        await conn.run_sync(settings.DBBaseModel.metadata.create_all)
    
    await engine.dispose()
    print("Tabelas criadas com sucesso!")

if __name__ == "__main__":
    print("Criando as tabelas no banco")
    asyncio.run(create_tables())
