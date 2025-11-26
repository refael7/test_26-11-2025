from fastapi import APIRouter, HTTPException, status
from app.schemas.agent_schemas import AgentCreate, AgentLogin, AgentResponse
from app.services import agent_service

router = APIRouter()


@router.post("/register", response_model=AgentResponse, status_code=201)
def register_agent_endpoint(agent_data: AgentCreate):

    try:
        agent = agent_service.create_agent(
            name=agent_data.name,
            username=agent_data.username,
            password=agent_data.password
        )
        return AgentResponse.model_validate(agent)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create agent: {str(e)}"
        )


@router.post("/login", response_model=AgentResponse)
def login_agent_endpoint(login_data: AgentLogin):
    try:
        agent = agent_service.authenticate_agent(
            username=login_data.username,
            password=login_data.password
        )
        if not agent:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )
        return AgentResponse.model_validate(agent)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {str(e)}"
        )