# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayMcpServerTargetConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'endpoint': 'str',
        'server_type': 'str',
        'mcp_instance_id': 'str',
        'mcp_instance_source': 'str'
    }

    attribute_map = {
        'endpoint': 'endpoint',
        'server_type': 'server_type',
        'mcp_instance_id': 'mcp_instance_id',
        'mcp_instance_source': 'mcp_instance_source'
    }

    def __init__(self, endpoint=None, server_type=None, mcp_instance_id=None, mcp_instance_source=None):
        r"""CoreGatewayMcpServerTargetConfiguration

        The model defined in huaweicloud sdk

        :param endpoint: **参数解释：** MCP服务器端点 URL。 **约束限制：** 不涉及。 **取值范围：** 长度为 1-512个字符，匹配以 https:// 开头的任意字符串，符合正则条件https://.*。 **默认取值：** 不涉及。 
        :type endpoint: str
        :param server_type: **参数解释：** MCP 服务器类型。 **约束限制：** 不涉及。 **取值范围：** - &#x60;sse&#x60;: 使用 Server-Sent Events 长连接 - &#x60;streamable_http&#x60;: 使用可流式 HTTP 请求 **默认取值：** 不涉及。 
        :type server_type: str
        :param mcp_instance_id: **参数解释：**                                                                           MCP 实例 ID，快速部署（\&quot;从我的资产选择\&quot;）时传入，后端据此自动获取该实例的鉴权凭证并创建出站身份。               **约束限制：**                                                                           mcp_instance_source 为 studio（快速部署）时必填；缺省或为 other（手动模式，默认）时不传（传入返回参数错误）。    **取值范围：**                                                                           长度为 1-64 个字符，匹配 ^[a-zA-Z0-9_()\\-]{1,64}$，取值为资产中心 MCP 实例的ID（实例列表/详情接口响应的 id 字段）。          **默认取值：**                                                                           不涉及。  
        :type mcp_instance_id: str
        :param mcp_instance_source: **参数解释：**                                                                           MCP 实例的来源系统，决定 mcp_server 各字段的组合方式，后端据此路由到对应来源系统。               **约束限制：**                                                                           三态组合规则（违反返回参数错误）：缺省或 other（手动模式，默认）时 endpoint、server_type 必填且 mcp_instance_id 不传；studio（快速部署）时 mcp_instance_id 必填且 endpoint、server_type 不传（由后端从 MCP 公开接口取值填入）。当前版本仅支持 studio 与 other，传入 runtime返回参数错误（预留值，未来 runtime 来源接入时放行）。                     **取值范围：**                                                                           - studio: 资产中心（Agent Studio），快速部署                                                       - runtime: 平台 runtime（预留，当前返回参数错误）  - other: 手动模式（前端自填 endpoint/server_type，存量语义） **默认取值：**                                                                           缺省时按 other 处理（手动模式），存量调用零影响。 
        :type mcp_instance_source: str
        """
        
        

        self._endpoint = None
        self._server_type = None
        self._mcp_instance_id = None
        self._mcp_instance_source = None
        self.discriminator = None

        if endpoint is not None:
            self.endpoint = endpoint
        if server_type is not None:
            self.server_type = server_type
        if mcp_instance_id is not None:
            self.mcp_instance_id = mcp_instance_id
        if mcp_instance_source is not None:
            self.mcp_instance_source = mcp_instance_source

    @property
    def endpoint(self):
        r"""Gets the endpoint of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：** MCP服务器端点 URL。 **约束限制：** 不涉及。 **取值范围：** 长度为 1-512个字符，匹配以 https:// 开头的任意字符串，符合正则条件https://.*。 **默认取值：** 不涉及。 

        :return: The endpoint of this CoreGatewayMcpServerTargetConfiguration.
        :rtype: str
        """
        return self._endpoint

    @endpoint.setter
    def endpoint(self, endpoint):
        r"""Sets the endpoint of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：** MCP服务器端点 URL。 **约束限制：** 不涉及。 **取值范围：** 长度为 1-512个字符，匹配以 https:// 开头的任意字符串，符合正则条件https://.*。 **默认取值：** 不涉及。 

        :param endpoint: The endpoint of this CoreGatewayMcpServerTargetConfiguration.
        :type endpoint: str
        """
        self._endpoint = endpoint

    @property
    def server_type(self):
        r"""Gets the server_type of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：** MCP 服务器类型。 **约束限制：** 不涉及。 **取值范围：** - `sse`: 使用 Server-Sent Events 长连接 - `streamable_http`: 使用可流式 HTTP 请求 **默认取值：** 不涉及。 

        :return: The server_type of this CoreGatewayMcpServerTargetConfiguration.
        :rtype: str
        """
        return self._server_type

    @server_type.setter
    def server_type(self, server_type):
        r"""Sets the server_type of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：** MCP 服务器类型。 **约束限制：** 不涉及。 **取值范围：** - `sse`: 使用 Server-Sent Events 长连接 - `streamable_http`: 使用可流式 HTTP 请求 **默认取值：** 不涉及。 

        :param server_type: The server_type of this CoreGatewayMcpServerTargetConfiguration.
        :type server_type: str
        """
        self._server_type = server_type

    @property
    def mcp_instance_id(self):
        r"""Gets the mcp_instance_id of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：**                                                                           MCP 实例 ID，快速部署（\"从我的资产选择\"）时传入，后端据此自动获取该实例的鉴权凭证并创建出站身份。               **约束限制：**                                                                           mcp_instance_source 为 studio（快速部署）时必填；缺省或为 other（手动模式，默认）时不传（传入返回参数错误）。    **取值范围：**                                                                           长度为 1-64 个字符，匹配 ^[a-zA-Z0-9_()\\-]{1,64}$，取值为资产中心 MCP 实例的ID（实例列表/详情接口响应的 id 字段）。          **默认取值：**                                                                           不涉及。  

        :return: The mcp_instance_id of this CoreGatewayMcpServerTargetConfiguration.
        :rtype: str
        """
        return self._mcp_instance_id

    @mcp_instance_id.setter
    def mcp_instance_id(self, mcp_instance_id):
        r"""Sets the mcp_instance_id of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：**                                                                           MCP 实例 ID，快速部署（\"从我的资产选择\"）时传入，后端据此自动获取该实例的鉴权凭证并创建出站身份。               **约束限制：**                                                                           mcp_instance_source 为 studio（快速部署）时必填；缺省或为 other（手动模式，默认）时不传（传入返回参数错误）。    **取值范围：**                                                                           长度为 1-64 个字符，匹配 ^[a-zA-Z0-9_()\\-]{1,64}$，取值为资产中心 MCP 实例的ID（实例列表/详情接口响应的 id 字段）。          **默认取值：**                                                                           不涉及。  

        :param mcp_instance_id: The mcp_instance_id of this CoreGatewayMcpServerTargetConfiguration.
        :type mcp_instance_id: str
        """
        self._mcp_instance_id = mcp_instance_id

    @property
    def mcp_instance_source(self):
        r"""Gets the mcp_instance_source of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：**                                                                           MCP 实例的来源系统，决定 mcp_server 各字段的组合方式，后端据此路由到对应来源系统。               **约束限制：**                                                                           三态组合规则（违反返回参数错误）：缺省或 other（手动模式，默认）时 endpoint、server_type 必填且 mcp_instance_id 不传；studio（快速部署）时 mcp_instance_id 必填且 endpoint、server_type 不传（由后端从 MCP 公开接口取值填入）。当前版本仅支持 studio 与 other，传入 runtime返回参数错误（预留值，未来 runtime 来源接入时放行）。                     **取值范围：**                                                                           - studio: 资产中心（Agent Studio），快速部署                                                       - runtime: 平台 runtime（预留，当前返回参数错误）  - other: 手动模式（前端自填 endpoint/server_type，存量语义） **默认取值：**                                                                           缺省时按 other 处理（手动模式），存量调用零影响。 

        :return: The mcp_instance_source of this CoreGatewayMcpServerTargetConfiguration.
        :rtype: str
        """
        return self._mcp_instance_source

    @mcp_instance_source.setter
    def mcp_instance_source(self, mcp_instance_source):
        r"""Sets the mcp_instance_source of this CoreGatewayMcpServerTargetConfiguration.

        **参数解释：**                                                                           MCP 实例的来源系统，决定 mcp_server 各字段的组合方式，后端据此路由到对应来源系统。               **约束限制：**                                                                           三态组合规则（违反返回参数错误）：缺省或 other（手动模式，默认）时 endpoint、server_type 必填且 mcp_instance_id 不传；studio（快速部署）时 mcp_instance_id 必填且 endpoint、server_type 不传（由后端从 MCP 公开接口取值填入）。当前版本仅支持 studio 与 other，传入 runtime返回参数错误（预留值，未来 runtime 来源接入时放行）。                     **取值范围：**                                                                           - studio: 资产中心（Agent Studio），快速部署                                                       - runtime: 平台 runtime（预留，当前返回参数错误）  - other: 手动模式（前端自填 endpoint/server_type，存量语义） **默认取值：**                                                                           缺省时按 other 处理（手动模式），存量调用零影响。 

        :param mcp_instance_source: The mcp_instance_source of this CoreGatewayMcpServerTargetConfiguration.
        :type mcp_instance_source: str
        """
        self._mcp_instance_source = mcp_instance_source

    def to_dict(self):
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
        if not isinstance(other, CoreGatewayMcpServerTargetConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
