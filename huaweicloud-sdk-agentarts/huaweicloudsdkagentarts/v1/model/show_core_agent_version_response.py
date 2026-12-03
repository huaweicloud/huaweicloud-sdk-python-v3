# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreAgentVersionResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_id': 'str',
        'name': 'str',
        'description': 'str',
        'environment_id': 'str',
        'agent_gateway_id': 'str',
        'model': 'list[CoreAgentModelConfigResp]',
        'system_prompt': 'str',
        'allowed_tools': 'list[str]',
        'skills': 'list[CoreAgentSkill]',
        'identity_configuration': 'CoreAgentIdentityConfiguration',
        'workload_identity_urn': 'str',
        'access_endpoint': 'str',
        'execution_agency_name': 'str',
        'enable_restricted_credentials': 'bool',
        'lifecycle_config': 'CoreAgentResponseBodyLifecycleConfig',
        'observability': 'CoreAgentObservabilityConfiguration',
        'latest_version': 'str',
        'created_by': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'name': 'name',
        'description': 'description',
        'environment_id': 'environment_id',
        'agent_gateway_id': 'agent_gateway_id',
        'model': 'model',
        'system_prompt': 'system_prompt',
        'allowed_tools': 'allowed_tools',
        'skills': 'skills',
        'identity_configuration': 'identity_configuration',
        'workload_identity_urn': 'workload_identity_urn',
        'access_endpoint': 'access_endpoint',
        'execution_agency_name': 'execution_agency_name',
        'enable_restricted_credentials': 'enable_restricted_credentials',
        'lifecycle_config': 'lifecycle_config',
        'observability': 'observability',
        'latest_version': 'latest_version',
        'created_by': 'created_by',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'tags': 'tags'
    }

    def __init__(self, agent_id=None, name=None, description=None, environment_id=None, agent_gateway_id=None, model=None, system_prompt=None, allowed_tools=None, skills=None, identity_configuration=None, workload_identity_urn=None, access_endpoint=None, execution_agency_name=None, enable_restricted_credentials=None, lifecycle_config=None, observability=None, latest_version=None, created_by=None, created_at=None, updated_at=None, tags=None):
        r"""ShowCoreAgentVersionResponse

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 智能体唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type agent_id: str
        :param name: **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。
        :type name: str
        :param description: **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。
        :type description: str
        :param environment_id: **参数解释**： 关联的环境ID，创建后不可修改。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type environment_id: str
        :param agent_gateway_id: **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type agent_gateway_id: str
        :param model: **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfigResp`]
        :param system_prompt: **参数解释**： 系统提示词。 **取值范围**： 长度为0-32768个字符。
        :type system_prompt: str
        :param allowed_tools: **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **取值范围**： 不涉及。
        :type allowed_tools: list[str]
        :param skills: **参数解释**： 技能列表，来源于我的资产，上限50个。 **取值范围**： 不涉及。
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        :param identity_configuration: 
        :type identity_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        :param workload_identity_urn: **参数解释**： 工作负载身份URN，由系统自动生成，用于运行时身份认证。未配置时为null。 **取值范围**： 长度为0-512个字符，可包含小写字母、数字、冒号、下划线和中划线（IAMURN格式）。
        :type workload_identity_urn: str
        :param access_endpoint: **参数解释**： 智能体的访问端点URL，由系统自动生成。未配置时为null。 **取值范围**： 长度为0-512个字符。
        :type access_endpoint: str
        :param execution_agency_name: **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。未配置时为null。 **取值范围**： 长度为1-64个字符。
        :type execution_agency_name: str
        :param enable_restricted_credentials: **参数解释**： 凭证防盗取开关。true表示智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断；false表示不绑定。 **取值范围**: - true：已开启凭证防盗取 - false：未开启
        :type enable_restricted_credentials: bool
        :param lifecycle_config: 
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.CoreAgentResponseBodyLifecycleConfig`
        :param observability: 
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        :param latest_version: **参数解释**： 最新版本号。创建时为v1，每次更新由平台自动递增。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。
        :type latest_version: str
        :param created_by: **参数解释**： 创建者用户ID，由系统自动记录。 **取值范围**： 长度为0-128个字符。
        :type created_by: str
        :param created_at: **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。
        :type created_at: datetime
        :param updated_at: **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。
        :type updated_at: datetime
        :param tags: **参数解释**： 智能体标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        super().__init__()

        self._agent_id = None
        self._name = None
        self._description = None
        self._environment_id = None
        self._agent_gateway_id = None
        self._model = None
        self._system_prompt = None
        self._allowed_tools = None
        self._skills = None
        self._identity_configuration = None
        self._workload_identity_urn = None
        self._access_endpoint = None
        self._execution_agency_name = None
        self._enable_restricted_credentials = None
        self._lifecycle_config = None
        self._observability = None
        self._latest_version = None
        self._created_by = None
        self._created_at = None
        self._updated_at = None
        self._tags = None
        self.discriminator = None

        if agent_id is not None:
            self.agent_id = agent_id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if environment_id is not None:
            self.environment_id = environment_id
        if agent_gateway_id is not None:
            self.agent_gateway_id = agent_gateway_id
        if model is not None:
            self.model = model
        if system_prompt is not None:
            self.system_prompt = system_prompt
        if allowed_tools is not None:
            self.allowed_tools = allowed_tools
        if skills is not None:
            self.skills = skills
        if identity_configuration is not None:
            self.identity_configuration = identity_configuration
        if workload_identity_urn is not None:
            self.workload_identity_urn = workload_identity_urn
        if access_endpoint is not None:
            self.access_endpoint = access_endpoint
        if execution_agency_name is not None:
            self.execution_agency_name = execution_agency_name
        if enable_restricted_credentials is not None:
            self.enable_restricted_credentials = enable_restricted_credentials
        if lifecycle_config is not None:
            self.lifecycle_config = lifecycle_config
        if observability is not None:
            self.observability = observability
        if latest_version is not None:
            self.latest_version = latest_version
        if created_by is not None:
            self.created_by = created_by
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if tags is not None:
            self.tags = tags

    @property
    def agent_id(self):
        r"""Gets the agent_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The agent_id of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param agent_id: The agent_id of this ShowCoreAgentVersionResponse.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def name(self):
        r"""Gets the name of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。

        :return: The name of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。

        :param name: The name of this ShowCoreAgentVersionResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :return: The description of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :param description: The description of this ShowCoreAgentVersionResponse.
        :type description: str
        """
        self._description = description

    @property
    def environment_id(self):
        r"""Gets the environment_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 关联的环境ID，创建后不可修改。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The environment_id of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 关联的环境ID，创建后不可修改。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param environment_id: The environment_id of this ShowCoreAgentVersionResponse.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def agent_gateway_id(self):
        r"""Gets the agent_gateway_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The agent_gateway_id of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._agent_gateway_id

    @agent_gateway_id.setter
    def agent_gateway_id(self, agent_gateway_id):
        r"""Sets the agent_gateway_id of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param agent_gateway_id: The agent_gateway_id of this ShowCoreAgentVersionResponse.
        :type agent_gateway_id: str
        """
        self._agent_gateway_id = agent_gateway_id

    @property
    def model(self):
        r"""Gets the model of this ShowCoreAgentVersionResponse.

        **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。

        :return: The model of this ShowCoreAgentVersionResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfigResp`]
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this ShowCoreAgentVersionResponse.

        **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。

        :param model: The model of this ShowCoreAgentVersionResponse.
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfigResp`]
        """
        self._model = model

    @property
    def system_prompt(self):
        r"""Gets the system_prompt of this ShowCoreAgentVersionResponse.

        **参数解释**： 系统提示词。 **取值范围**： 长度为0-32768个字符。

        :return: The system_prompt of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._system_prompt

    @system_prompt.setter
    def system_prompt(self, system_prompt):
        r"""Sets the system_prompt of this ShowCoreAgentVersionResponse.

        **参数解释**： 系统提示词。 **取值范围**： 长度为0-32768个字符。

        :param system_prompt: The system_prompt of this ShowCoreAgentVersionResponse.
        :type system_prompt: str
        """
        self._system_prompt = system_prompt

    @property
    def allowed_tools(self):
        r"""Gets the allowed_tools of this ShowCoreAgentVersionResponse.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **取值范围**： 不涉及。

        :return: The allowed_tools of this ShowCoreAgentVersionResponse.
        :rtype: list[str]
        """
        return self._allowed_tools

    @allowed_tools.setter
    def allowed_tools(self, allowed_tools):
        r"""Sets the allowed_tools of this ShowCoreAgentVersionResponse.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **取值范围**： 不涉及。

        :param allowed_tools: The allowed_tools of this ShowCoreAgentVersionResponse.
        :type allowed_tools: list[str]
        """
        self._allowed_tools = allowed_tools

    @property
    def skills(self):
        r"""Gets the skills of this ShowCoreAgentVersionResponse.

        **参数解释**： 技能列表，来源于我的资产，上限50个。 **取值范围**： 不涉及。

        :return: The skills of this ShowCoreAgentVersionResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        """
        return self._skills

    @skills.setter
    def skills(self, skills):
        r"""Sets the skills of this ShowCoreAgentVersionResponse.

        **参数解释**： 技能列表，来源于我的资产，上限50个。 **取值范围**： 不涉及。

        :param skills: The skills of this ShowCoreAgentVersionResponse.
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        """
        self._skills = skills

    @property
    def identity_configuration(self):
        r"""Gets the identity_configuration of this ShowCoreAgentVersionResponse.

        :return: The identity_configuration of this ShowCoreAgentVersionResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        """
        return self._identity_configuration

    @identity_configuration.setter
    def identity_configuration(self, identity_configuration):
        r"""Sets the identity_configuration of this ShowCoreAgentVersionResponse.

        :param identity_configuration: The identity_configuration of this ShowCoreAgentVersionResponse.
        :type identity_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        """
        self._identity_configuration = identity_configuration

    @property
    def workload_identity_urn(self):
        r"""Gets the workload_identity_urn of this ShowCoreAgentVersionResponse.

        **参数解释**： 工作负载身份URN，由系统自动生成，用于运行时身份认证。未配置时为null。 **取值范围**： 长度为0-512个字符，可包含小写字母、数字、冒号、下划线和中划线（IAMURN格式）。

        :return: The workload_identity_urn of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._workload_identity_urn

    @workload_identity_urn.setter
    def workload_identity_urn(self, workload_identity_urn):
        r"""Sets the workload_identity_urn of this ShowCoreAgentVersionResponse.

        **参数解释**： 工作负载身份URN，由系统自动生成，用于运行时身份认证。未配置时为null。 **取值范围**： 长度为0-512个字符，可包含小写字母、数字、冒号、下划线和中划线（IAMURN格式）。

        :param workload_identity_urn: The workload_identity_urn of this ShowCoreAgentVersionResponse.
        :type workload_identity_urn: str
        """
        self._workload_identity_urn = workload_identity_urn

    @property
    def access_endpoint(self):
        r"""Gets the access_endpoint of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体的访问端点URL，由系统自动生成。未配置时为null。 **取值范围**： 长度为0-512个字符。

        :return: The access_endpoint of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._access_endpoint

    @access_endpoint.setter
    def access_endpoint(self, access_endpoint):
        r"""Sets the access_endpoint of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体的访问端点URL，由系统自动生成。未配置时为null。 **取值范围**： 长度为0-512个字符。

        :param access_endpoint: The access_endpoint of this ShowCoreAgentVersionResponse.
        :type access_endpoint: str
        """
        self._access_endpoint = access_endpoint

    @property
    def execution_agency_name(self):
        r"""Gets the execution_agency_name of this ShowCoreAgentVersionResponse.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。未配置时为null。 **取值范围**： 长度为1-64个字符。

        :return: The execution_agency_name of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._execution_agency_name

    @execution_agency_name.setter
    def execution_agency_name(self, execution_agency_name):
        r"""Sets the execution_agency_name of this ShowCoreAgentVersionResponse.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。未配置时为null。 **取值范围**： 长度为1-64个字符。

        :param execution_agency_name: The execution_agency_name of this ShowCoreAgentVersionResponse.
        :type execution_agency_name: str
        """
        self._execution_agency_name = execution_agency_name

    @property
    def enable_restricted_credentials(self):
        r"""Gets the enable_restricted_credentials of this ShowCoreAgentVersionResponse.

        **参数解释**： 凭证防盗取开关。true表示智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断；false表示不绑定。 **取值范围**: - true：已开启凭证防盗取 - false：未开启

        :return: The enable_restricted_credentials of this ShowCoreAgentVersionResponse.
        :rtype: bool
        """
        return self._enable_restricted_credentials

    @enable_restricted_credentials.setter
    def enable_restricted_credentials(self, enable_restricted_credentials):
        r"""Sets the enable_restricted_credentials of this ShowCoreAgentVersionResponse.

        **参数解释**： 凭证防盗取开关。true表示智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断；false表示不绑定。 **取值范围**: - true：已开启凭证防盗取 - false：未开启

        :param enable_restricted_credentials: The enable_restricted_credentials of this ShowCoreAgentVersionResponse.
        :type enable_restricted_credentials: bool
        """
        self._enable_restricted_credentials = enable_restricted_credentials

    @property
    def lifecycle_config(self):
        r"""Gets the lifecycle_config of this ShowCoreAgentVersionResponse.

        :return: The lifecycle_config of this ShowCoreAgentVersionResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentResponseBodyLifecycleConfig`
        """
        return self._lifecycle_config

    @lifecycle_config.setter
    def lifecycle_config(self, lifecycle_config):
        r"""Sets the lifecycle_config of this ShowCoreAgentVersionResponse.

        :param lifecycle_config: The lifecycle_config of this ShowCoreAgentVersionResponse.
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.CoreAgentResponseBodyLifecycleConfig`
        """
        self._lifecycle_config = lifecycle_config

    @property
    def observability(self):
        r"""Gets the observability of this ShowCoreAgentVersionResponse.

        :return: The observability of this ShowCoreAgentVersionResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        return self._observability

    @observability.setter
    def observability(self, observability):
        r"""Sets the observability of this ShowCoreAgentVersionResponse.

        :param observability: The observability of this ShowCoreAgentVersionResponse.
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        self._observability = observability

    @property
    def latest_version(self):
        r"""Gets the latest_version of this ShowCoreAgentVersionResponse.

        **参数解释**： 最新版本号。创建时为v1，每次更新由平台自动递增。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。

        :return: The latest_version of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._latest_version

    @latest_version.setter
    def latest_version(self, latest_version):
        r"""Sets the latest_version of this ShowCoreAgentVersionResponse.

        **参数解释**： 最新版本号。创建时为v1，每次更新由平台自动递增。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。

        :param latest_version: The latest_version of this ShowCoreAgentVersionResponse.
        :type latest_version: str
        """
        self._latest_version = latest_version

    @property
    def created_by(self):
        r"""Gets the created_by of this ShowCoreAgentVersionResponse.

        **参数解释**： 创建者用户ID，由系统自动记录。 **取值范围**： 长度为0-128个字符。

        :return: The created_by of this ShowCoreAgentVersionResponse.
        :rtype: str
        """
        return self._created_by

    @created_by.setter
    def created_by(self, created_by):
        r"""Sets the created_by of this ShowCoreAgentVersionResponse.

        **参数解释**： 创建者用户ID，由系统自动记录。 **取值范围**： 长度为0-128个字符。

        :param created_by: The created_by of this ShowCoreAgentVersionResponse.
        :type created_by: str
        """
        self._created_by = created_by

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowCoreAgentVersionResponse.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :return: The created_at of this ShowCoreAgentVersionResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowCoreAgentVersionResponse.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :param created_at: The created_at of this ShowCoreAgentVersionResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowCoreAgentVersionResponse.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :return: The updated_at of this ShowCoreAgentVersionResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowCoreAgentVersionResponse.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :param updated_at: The updated_at of this ShowCoreAgentVersionResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def tags(self):
        r"""Gets the tags of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The tags of this ShowCoreAgentVersionResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowCoreAgentVersionResponse.

        **参数解释**： 智能体标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param tags: The tags of this ShowCoreAgentVersionResponse.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        self._tags = tags

    def to_dict(self):
        import warnings
        warnings.warn("ShowCoreAgentVersionResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ShowCoreAgentVersionResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
