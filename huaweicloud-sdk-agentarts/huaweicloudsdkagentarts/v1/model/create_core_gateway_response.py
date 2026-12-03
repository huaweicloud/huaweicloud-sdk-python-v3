# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreGatewayResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'gateway_id': 'str',
        'name': 'str',
        'description': 'str',
        'status': 'str',
        'protocol_type': 'str',
        'protocol_configuration': 'CoreGatewayProtocolConfiguration',
        'authorizer_type': 'str',
        'agency_name': 'str',
        'endpoint_url': 'str',
        'endpoint_urls': 'list[str]',
        'log_delivery_configuration': 'CoreGatewayLogDeliveryConfiguration',
        'workload_identity': 'CoreGatewayWorkloadIdentity',
        'agent_gateway_id': 'str',
        'outbound_network_configuration': 'CoreGatewayOutboundNetworkConfiguration',
        'is_check_permission': 'bool',
        'tags': 'list[CoreGatewayTag]',
        'policy_engine_configuration': 'CoreGatewayPolicyEngineConfiguration',
        'created_at': 'datetime',
        'updated_at': 'datetime'
    }

    attribute_map = {
        'gateway_id': 'gateway_id',
        'name': 'name',
        'description': 'description',
        'status': 'status',
        'protocol_type': 'protocol_type',
        'protocol_configuration': 'protocol_configuration',
        'authorizer_type': 'authorizer_type',
        'agency_name': 'agency_name',
        'endpoint_url': 'endpoint_url',
        'endpoint_urls': 'endpoint_urls',
        'log_delivery_configuration': 'log_delivery_configuration',
        'workload_identity': 'workload_identity',
        'agent_gateway_id': 'agent_gateway_id',
        'outbound_network_configuration': 'outbound_network_configuration',
        'is_check_permission': 'is_check_permission',
        'tags': 'tags',
        'policy_engine_configuration': 'policy_engine_configuration',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, gateway_id=None, name=None, description=None, status=None, protocol_type=None, protocol_configuration=None, authorizer_type=None, agency_name=None, endpoint_url=None, endpoint_urls=None, log_delivery_configuration=None, workload_identity=None, agent_gateway_id=None, outbound_network_configuration=None, is_check_permission=None, tags=None, policy_engine_configuration=None, created_at=None, updated_at=None):
        r"""CreateCoreGatewayResponse

        The model defined in huaweicloud sdk

        :param gateway_id: **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 &gt; 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type gateway_id: str
        :param name: **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 
        :type name: str
        :param description: **参数解释：** 网关的详细描述。 **取值范围：** 长度为 1-1000 个字符。 
        :type description: str
        :param status: **参数解释：** 网关的当前状态。 **取值范围：** - &#x60;active&#x60;: 运行中 - &#x60;inactive&#x60;: 已停用 - &#x60;creating&#x60;: 创建中 - &#x60;deleting&#x60;: 删除中 - &#x60;updating&#x60;: 更新中 - &#x60;failed&#x60;: 创建或运行失败 
        :type status: str
        :param protocol_type: **参数解释：** 网关协议类型。 **取值范围：** - &#x60;mcp&#x60;: 模型上下文协议（Model Context Protocol） 
        :type protocol_type: str
        :param protocol_configuration: 
        :type protocol_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayProtocolConfiguration`
        :param authorizer_type: **参数解释：** 入站认证类型，查询响应中不返回配置详情，可通过 workload_identity.urn 获取入站认证配置详情。 **取值范围：** - &#x60;custom_jwt&#x60;: 使用自定义 JWT 认证 - &#x60;iam&#x60;: 使用 IAM 认证 - &#x60;api_key&#x60;: 使用 API 密钥认证 
        :type authorizer_type: str
        :param agency_name: **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 
        :type agency_name: str
        :param endpoint_url: **参数解释：** 访问网关的 URL 端点。 **取值范围：** 长度为 1-512 个字符。 - 示例：https://gateway-fo2ao8pg-beta1-gw-gu2geoldgz.cn-southwest-301.huaweicloud-agentarts.com 
        :type endpoint_url: str
        :param endpoint_urls: **参数解释：** 访问网关的URL列表。 **取值范围：** 数组长度为1-10个。 
        :type endpoint_urls: list[str]
        :param log_delivery_configuration: 
        :type log_delivery_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayLogDeliveryConfiguration`
        :param workload_identity: 
        :type workload_identity: :class:`huaweicloudsdkagentarts.v1.CoreGatewayWorkloadIdentity`
        :param agent_gateway_id: **参数解释：** AgentGateway ID，关联底层 AgentGateway 实例。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type agent_gateway_id: str
        :param outbound_network_configuration: 
        :type outbound_network_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayOutboundNetworkConfiguration`
        :param is_check_permission: **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 
        :type is_check_permission: bool
        :param tags: **参数解释：** 资源标签列表。 **取值范围：** 数组长度为0-20。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        :param policy_engine_configuration: 
        :type policy_engine_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayPolicyEngineConfiguration`
        :param created_at: **参数解释：** 网关创建时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 
        :type created_at: datetime
        :param updated_at: **参数解释：** 网关最后更新时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 
        :type updated_at: datetime
        """
        
        super().__init__()

        self._gateway_id = None
        self._name = None
        self._description = None
        self._status = None
        self._protocol_type = None
        self._protocol_configuration = None
        self._authorizer_type = None
        self._agency_name = None
        self._endpoint_url = None
        self._endpoint_urls = None
        self._log_delivery_configuration = None
        self._workload_identity = None
        self._agent_gateway_id = None
        self._outbound_network_configuration = None
        self._is_check_permission = None
        self._tags = None
        self._policy_engine_configuration = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if gateway_id is not None:
            self.gateway_id = gateway_id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
        if protocol_type is not None:
            self.protocol_type = protocol_type
        if protocol_configuration is not None:
            self.protocol_configuration = protocol_configuration
        if authorizer_type is not None:
            self.authorizer_type = authorizer_type
        if agency_name is not None:
            self.agency_name = agency_name
        if endpoint_url is not None:
            self.endpoint_url = endpoint_url
        if endpoint_urls is not None:
            self.endpoint_urls = endpoint_urls
        if log_delivery_configuration is not None:
            self.log_delivery_configuration = log_delivery_configuration
        if workload_identity is not None:
            self.workload_identity = workload_identity
        if agent_gateway_id is not None:
            self.agent_gateway_id = agent_gateway_id
        if outbound_network_configuration is not None:
            self.outbound_network_configuration = outbound_network_configuration
        if is_check_permission is not None:
            self.is_check_permission = is_check_permission
        if tags is not None:
            self.tags = tags
        if policy_engine_configuration is not None:
            self.policy_engine_configuration = policy_engine_configuration
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def gateway_id(self):
        r"""Gets the gateway_id of this CreateCoreGatewayResponse.

        **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The gateway_id of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._gateway_id

    @gateway_id.setter
    def gateway_id(self, gateway_id):
        r"""Sets the gateway_id of this CreateCoreGatewayResponse.

        **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param gateway_id: The gateway_id of this CreateCoreGatewayResponse.
        :type gateway_id: str
        """
        self._gateway_id = gateway_id

    @property
    def name(self):
        r"""Gets the name of this CreateCoreGatewayResponse.

        **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 

        :return: The name of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCoreGatewayResponse.

        **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 

        :param name: The name of this CreateCoreGatewayResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCoreGatewayResponse.

        **参数解释：** 网关的详细描述。 **取值范围：** 长度为 1-1000 个字符。 

        :return: The description of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCoreGatewayResponse.

        **参数解释：** 网关的详细描述。 **取值范围：** 长度为 1-1000 个字符。 

        :param description: The description of this CreateCoreGatewayResponse.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this CreateCoreGatewayResponse.

        **参数解释：** 网关的当前状态。 **取值范围：** - `active`: 运行中 - `inactive`: 已停用 - `creating`: 创建中 - `deleting`: 删除中 - `updating`: 更新中 - `failed`: 创建或运行失败 

        :return: The status of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CreateCoreGatewayResponse.

        **参数解释：** 网关的当前状态。 **取值范围：** - `active`: 运行中 - `inactive`: 已停用 - `creating`: 创建中 - `deleting`: 删除中 - `updating`: 更新中 - `failed`: 创建或运行失败 

        :param status: The status of this CreateCoreGatewayResponse.
        :type status: str
        """
        self._status = status

    @property
    def protocol_type(self):
        r"""Gets the protocol_type of this CreateCoreGatewayResponse.

        **参数解释：** 网关协议类型。 **取值范围：** - `mcp`: 模型上下文协议（Model Context Protocol） 

        :return: The protocol_type of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._protocol_type

    @protocol_type.setter
    def protocol_type(self, protocol_type):
        r"""Sets the protocol_type of this CreateCoreGatewayResponse.

        **参数解释：** 网关协议类型。 **取值范围：** - `mcp`: 模型上下文协议（Model Context Protocol） 

        :param protocol_type: The protocol_type of this CreateCoreGatewayResponse.
        :type protocol_type: str
        """
        self._protocol_type = protocol_type

    @property
    def protocol_configuration(self):
        r"""Gets the protocol_configuration of this CreateCoreGatewayResponse.

        :return: The protocol_configuration of this CreateCoreGatewayResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayProtocolConfiguration`
        """
        return self._protocol_configuration

    @protocol_configuration.setter
    def protocol_configuration(self, protocol_configuration):
        r"""Sets the protocol_configuration of this CreateCoreGatewayResponse.

        :param protocol_configuration: The protocol_configuration of this CreateCoreGatewayResponse.
        :type protocol_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayProtocolConfiguration`
        """
        self._protocol_configuration = protocol_configuration

    @property
    def authorizer_type(self):
        r"""Gets the authorizer_type of this CreateCoreGatewayResponse.

        **参数解释：** 入站认证类型，查询响应中不返回配置详情，可通过 workload_identity.urn 获取入站认证配置详情。 **取值范围：** - `custom_jwt`: 使用自定义 JWT 认证 - `iam`: 使用 IAM 认证 - `api_key`: 使用 API 密钥认证 

        :return: The authorizer_type of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._authorizer_type

    @authorizer_type.setter
    def authorizer_type(self, authorizer_type):
        r"""Sets the authorizer_type of this CreateCoreGatewayResponse.

        **参数解释：** 入站认证类型，查询响应中不返回配置详情，可通过 workload_identity.urn 获取入站认证配置详情。 **取值范围：** - `custom_jwt`: 使用自定义 JWT 认证 - `iam`: 使用 IAM 认证 - `api_key`: 使用 API 密钥认证 

        :param authorizer_type: The authorizer_type of this CreateCoreGatewayResponse.
        :type authorizer_type: str
        """
        self._authorizer_type = authorizer_type

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CreateCoreGatewayResponse.

        **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 

        :return: The agency_name of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CreateCoreGatewayResponse.

        **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 

        :param agency_name: The agency_name of this CreateCoreGatewayResponse.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def endpoint_url(self):
        r"""Gets the endpoint_url of this CreateCoreGatewayResponse.

        **参数解释：** 访问网关的 URL 端点。 **取值范围：** 长度为 1-512 个字符。 - 示例：https://gateway-fo2ao8pg-beta1-gw-gu2geoldgz.cn-southwest-301.huaweicloud-agentarts.com 

        :return: The endpoint_url of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._endpoint_url

    @endpoint_url.setter
    def endpoint_url(self, endpoint_url):
        r"""Sets the endpoint_url of this CreateCoreGatewayResponse.

        **参数解释：** 访问网关的 URL 端点。 **取值范围：** 长度为 1-512 个字符。 - 示例：https://gateway-fo2ao8pg-beta1-gw-gu2geoldgz.cn-southwest-301.huaweicloud-agentarts.com 

        :param endpoint_url: The endpoint_url of this CreateCoreGatewayResponse.
        :type endpoint_url: str
        """
        self._endpoint_url = endpoint_url

    @property
    def endpoint_urls(self):
        r"""Gets the endpoint_urls of this CreateCoreGatewayResponse.

        **参数解释：** 访问网关的URL列表。 **取值范围：** 数组长度为1-10个。 

        :return: The endpoint_urls of this CreateCoreGatewayResponse.
        :rtype: list[str]
        """
        return self._endpoint_urls

    @endpoint_urls.setter
    def endpoint_urls(self, endpoint_urls):
        r"""Sets the endpoint_urls of this CreateCoreGatewayResponse.

        **参数解释：** 访问网关的URL列表。 **取值范围：** 数组长度为1-10个。 

        :param endpoint_urls: The endpoint_urls of this CreateCoreGatewayResponse.
        :type endpoint_urls: list[str]
        """
        self._endpoint_urls = endpoint_urls

    @property
    def log_delivery_configuration(self):
        r"""Gets the log_delivery_configuration of this CreateCoreGatewayResponse.

        :return: The log_delivery_configuration of this CreateCoreGatewayResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayLogDeliveryConfiguration`
        """
        return self._log_delivery_configuration

    @log_delivery_configuration.setter
    def log_delivery_configuration(self, log_delivery_configuration):
        r"""Sets the log_delivery_configuration of this CreateCoreGatewayResponse.

        :param log_delivery_configuration: The log_delivery_configuration of this CreateCoreGatewayResponse.
        :type log_delivery_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayLogDeliveryConfiguration`
        """
        self._log_delivery_configuration = log_delivery_configuration

    @property
    def workload_identity(self):
        r"""Gets the workload_identity of this CreateCoreGatewayResponse.

        :return: The workload_identity of this CreateCoreGatewayResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayWorkloadIdentity`
        """
        return self._workload_identity

    @workload_identity.setter
    def workload_identity(self, workload_identity):
        r"""Sets the workload_identity of this CreateCoreGatewayResponse.

        :param workload_identity: The workload_identity of this CreateCoreGatewayResponse.
        :type workload_identity: :class:`huaweicloudsdkagentarts.v1.CoreGatewayWorkloadIdentity`
        """
        self._workload_identity = workload_identity

    @property
    def agent_gateway_id(self):
        r"""Gets the agent_gateway_id of this CreateCoreGatewayResponse.

        **参数解释：** AgentGateway ID，关联底层 AgentGateway 实例。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The agent_gateway_id of this CreateCoreGatewayResponse.
        :rtype: str
        """
        return self._agent_gateway_id

    @agent_gateway_id.setter
    def agent_gateway_id(self, agent_gateway_id):
        r"""Sets the agent_gateway_id of this CreateCoreGatewayResponse.

        **参数解释：** AgentGateway ID，关联底层 AgentGateway 实例。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param agent_gateway_id: The agent_gateway_id of this CreateCoreGatewayResponse.
        :type agent_gateway_id: str
        """
        self._agent_gateway_id = agent_gateway_id

    @property
    def outbound_network_configuration(self):
        r"""Gets the outbound_network_configuration of this CreateCoreGatewayResponse.

        :return: The outbound_network_configuration of this CreateCoreGatewayResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayOutboundNetworkConfiguration`
        """
        return self._outbound_network_configuration

    @outbound_network_configuration.setter
    def outbound_network_configuration(self, outbound_network_configuration):
        r"""Sets the outbound_network_configuration of this CreateCoreGatewayResponse.

        :param outbound_network_configuration: The outbound_network_configuration of this CreateCoreGatewayResponse.
        :type outbound_network_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayOutboundNetworkConfiguration`
        """
        self._outbound_network_configuration = outbound_network_configuration

    @property
    def is_check_permission(self):
        r"""Gets the is_check_permission of this CreateCoreGatewayResponse.

        **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 

        :return: The is_check_permission of this CreateCoreGatewayResponse.
        :rtype: bool
        """
        return self._is_check_permission

    @is_check_permission.setter
    def is_check_permission(self, is_check_permission):
        r"""Sets the is_check_permission of this CreateCoreGatewayResponse.

        **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 

        :param is_check_permission: The is_check_permission of this CreateCoreGatewayResponse.
        :type is_check_permission: bool
        """
        self._is_check_permission = is_check_permission

    @property
    def tags(self):
        r"""Gets the tags of this CreateCoreGatewayResponse.

        **参数解释：** 资源标签列表。 **取值范围：** 数组长度为0-20。 

        :return: The tags of this CreateCoreGatewayResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateCoreGatewayResponse.

        **参数解释：** 资源标签列表。 **取值范围：** 数组长度为0-20。 

        :param tags: The tags of this CreateCoreGatewayResponse.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        """
        self._tags = tags

    @property
    def policy_engine_configuration(self):
        r"""Gets the policy_engine_configuration of this CreateCoreGatewayResponse.

        :return: The policy_engine_configuration of this CreateCoreGatewayResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayPolicyEngineConfiguration`
        """
        return self._policy_engine_configuration

    @policy_engine_configuration.setter
    def policy_engine_configuration(self, policy_engine_configuration):
        r"""Sets the policy_engine_configuration of this CreateCoreGatewayResponse.

        :param policy_engine_configuration: The policy_engine_configuration of this CreateCoreGatewayResponse.
        :type policy_engine_configuration: :class:`huaweicloudsdkagentarts.v1.CoreGatewayPolicyEngineConfiguration`
        """
        self._policy_engine_configuration = policy_engine_configuration

    @property
    def created_at(self):
        r"""Gets the created_at of this CreateCoreGatewayResponse.

        **参数解释：** 网关创建时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 

        :return: The created_at of this CreateCoreGatewayResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CreateCoreGatewayResponse.

        **参数解释：** 网关创建时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 

        :param created_at: The created_at of this CreateCoreGatewayResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this CreateCoreGatewayResponse.

        **参数解释：** 网关最后更新时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 

        :return: The updated_at of this CreateCoreGatewayResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this CreateCoreGatewayResponse.

        **参数解释：** 网关最后更新时间戳。 **取值范围：** 遵循ISO 8601标准格式，例如：2022-11-09 16:37:24。 

        :param updated_at: The updated_at of this CreateCoreGatewayResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    def to_dict(self):
        import warnings
        warnings.warn("CreateCoreGatewayResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, CreateCoreGatewayResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
