from openenv.core.env_server.http_server import create_app
from my_env.server.environment import CodeReviewEnvironment
from my_env.models import Action, Observation

app = create_app(
    env=CodeReviewEnvironment,
    action_cls=Action,
    observation_cls=Observation,
    env_name="code-review-env"
)
