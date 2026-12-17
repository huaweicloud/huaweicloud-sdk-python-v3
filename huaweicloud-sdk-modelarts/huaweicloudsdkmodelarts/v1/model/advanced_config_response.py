# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AdvancedConfigResponse:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'deploy_timeout_minutes': 'int',
        'upgrade_config': 'UpgradeConfigResponse',
        'service_secret': 'ServiceSecretResponse',
        'dynamic_routing_enable': 'bool',
        'strategy': 'str',
        'metric_api_scheme': 'str',
        'metric_api_port': 'str',
        'metric_api_path': 'str',
        'ems_enable': 'bool',
        'custom_metrics_path': 'str',
        'mooncake_enable': 'bool',
        'port': 'int',
        'protocol': 'str',
        'network_isolation_enable': 'bool',
        'ports': 'list[PortConfig]',
        'internal_access': 'InternalAccess'
    }

    attribute_map = {
        'deploy_timeout_minutes': 'deploy_timeout_minutes',
        'upgrade_config': 'upgrade_config',
        'service_secret': 'service_secret',
        'dynamic_routing_enable': 'dynamic_routing_enable',
        'strategy': 'strategy',
        'metric_api_scheme': 'metric_api_scheme',
        'metric_api_port': 'metric_api_port',
        'metric_api_path': 'metric_api_path',
        'ems_enable': 'ems_enable',
        'custom_metrics_path': 'custom_metrics_path',
        'mooncake_enable': 'mooncake_enable',
        'port': 'port',
        'protocol': 'protocol',
        'network_isolation_enable': 'network_isolation_enable',
        'ports': 'ports',
        'internal_access': 'internal_access'
    }

    def __init__(self, deploy_timeout_minutes=None, upgrade_config=None, service_secret=None, dynamic_routing_enable=None, strategy=None, metric_api_scheme=None, metric_api_port=None, metric_api_path=None, ems_enable=None, custom_metrics_path=None, mooncake_enable=None, port=None, protocol=None, network_isolation_enable=None, ports=None, internal_access=None):
        r"""AdvancedConfigResponse

        The model defined in huaweicloud sdk

        :param deploy_timeout_minutes: **参数解释：** 部署超时时间。
        :type deploy_timeout_minutes: int
        :param upgrade_config: 
        :type upgrade_config: :class:`huaweicloudsdkmodelarts.v1.UpgradeConfigResponse`
        :param service_secret: 
        :type service_secret: :class:`huaweicloudsdkmodelarts.v1.ServiceSecretResponse`
        :param dynamic_routing_enable: **参数解释：** 智能路由开关。 **取值范围：** - TRUE：开启智能路由。 - FALSE：不开启智能路由。
        :type dynamic_routing_enable: bool
        :param strategy: **参数解释：** 智能路由策略。 **取值范围：** - ROUND_ROBIN：轮询。 - ORIGIN_IP_HASH：源IP哈希。 - MIN_CONN：最小连接数。 - MIN_FIRST_TOKEN_TIME：最小首token时延。 - COMPOSITE：综合负载。 - SLO_BASED：SLO优先级。
        :type strategy: str
        :param metric_api_scheme: **参数解释：** 指标接口服务请求协议。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。
        :type metric_api_scheme: str
        :param metric_api_port: **参数解释：** 指标接口端口号。 **取值范围：** [1, 65535]。
        :type metric_api_port: str
        :param metric_api_path: **参数解释：** 指标接口path。 **取值范围：** 默认值metrics。
        :type metric_api_path: str
        :param ems_enable: **参数解释：** 是否开启EMS加速。 **取值范围：** - TRUE：开启EMS加速。 - FALSE：不开启EMS加速。
        :type ems_enable: bool
        :param custom_metrics_path: **参数解释：** 自定义监控采集指标地址。
        :type custom_metrics_path: str
        :param mooncake_enable: **参数解释：** Mooncake缓存开关。 **约束限制：** 不涉及。 **取值范围：** - true：开启Mooncake缓存开关。 - false：关闭Mooncake缓存开关。 **默认取值：** false
        :type mooncake_enable: bool
        :param port: **参数解释：** 容器端口号。 **取值范围：** [1, 65535]。
        :type port: int
        :param protocol: **参数解释：** 服务请求协议。当选择WSS与WS时，服务接口会升级为WebSocket。开启WebSocket时，不支持同时设置“服务流量限制”。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。 - WSS：WebSocket Secure协议。 - WS：WebSocket协议。 - [TCP：传输控制协议。](tag:hws,hws_hk) - [NA：不使用任何协议。](tag:hws,hws_hk)
        :type protocol: str
        :param network_isolation_enable: **参数解释：** 网络隔离开关。开启后，部署实例之间的网络流量将被隔离，提升安全性。 **约束限制：** - 专属资源池：可传 true 或 false，不传时默认 true。 - 公共资源池：强制 true，传入 false 将返回 400 错误。 **取值范围：** - true：开启网络隔离。 - false：关闭网络隔离。 **默认取值：** true
        :type network_isolation_enable: bool
        :param ports: **参数解释：** 额外端口列表。除主端口（port 字段）外的其他监听端口。 **约束限制：** - 专属资源池：最多配置 10 个额外端口，端口号不能与主端口重复。 - 公共资源池：不支持额外端口，传入非空值将返回 400 错误。 **默认取值：** 不涉及（为空表示无额外端口）。
        :type ports: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        :param internal_access: 
        :type internal_access: :class:`huaweicloudsdkmodelarts.v1.InternalAccess`
        """
        
        

        self._deploy_timeout_minutes = None
        self._upgrade_config = None
        self._service_secret = None
        self._dynamic_routing_enable = None
        self._strategy = None
        self._metric_api_scheme = None
        self._metric_api_port = None
        self._metric_api_path = None
        self._ems_enable = None
        self._custom_metrics_path = None
        self._mooncake_enable = None
        self._port = None
        self._protocol = None
        self._network_isolation_enable = None
        self._ports = None
        self._internal_access = None
        self.discriminator = None

        if deploy_timeout_minutes is not None:
            self.deploy_timeout_minutes = deploy_timeout_minutes
        if upgrade_config is not None:
            self.upgrade_config = upgrade_config
        if service_secret is not None:
            self.service_secret = service_secret
        if dynamic_routing_enable is not None:
            self.dynamic_routing_enable = dynamic_routing_enable
        if strategy is not None:
            self.strategy = strategy
        if metric_api_scheme is not None:
            self.metric_api_scheme = metric_api_scheme
        if metric_api_port is not None:
            self.metric_api_port = metric_api_port
        if metric_api_path is not None:
            self.metric_api_path = metric_api_path
        if ems_enable is not None:
            self.ems_enable = ems_enable
        if custom_metrics_path is not None:
            self.custom_metrics_path = custom_metrics_path
        if mooncake_enable is not None:
            self.mooncake_enable = mooncake_enable
        if port is not None:
            self.port = port
        if protocol is not None:
            self.protocol = protocol
        if network_isolation_enable is not None:
            self.network_isolation_enable = network_isolation_enable
        if ports is not None:
            self.ports = ports
        if internal_access is not None:
            self.internal_access = internal_access

    @property
    def deploy_timeout_minutes(self):
        r"""Gets the deploy_timeout_minutes of this AdvancedConfigResponse.

        **参数解释：** 部署超时时间。

        :return: The deploy_timeout_minutes of this AdvancedConfigResponse.
        :rtype: int
        """
        return self._deploy_timeout_minutes

    @deploy_timeout_minutes.setter
    def deploy_timeout_minutes(self, deploy_timeout_minutes):
        r"""Sets the deploy_timeout_minutes of this AdvancedConfigResponse.

        **参数解释：** 部署超时时间。

        :param deploy_timeout_minutes: The deploy_timeout_minutes of this AdvancedConfigResponse.
        :type deploy_timeout_minutes: int
        """
        self._deploy_timeout_minutes = deploy_timeout_minutes

    @property
    def upgrade_config(self):
        r"""Gets the upgrade_config of this AdvancedConfigResponse.

        :return: The upgrade_config of this AdvancedConfigResponse.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.UpgradeConfigResponse`
        """
        return self._upgrade_config

    @upgrade_config.setter
    def upgrade_config(self, upgrade_config):
        r"""Sets the upgrade_config of this AdvancedConfigResponse.

        :param upgrade_config: The upgrade_config of this AdvancedConfigResponse.
        :type upgrade_config: :class:`huaweicloudsdkmodelarts.v1.UpgradeConfigResponse`
        """
        self._upgrade_config = upgrade_config

    @property
    def service_secret(self):
        r"""Gets the service_secret of this AdvancedConfigResponse.

        :return: The service_secret of this AdvancedConfigResponse.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ServiceSecretResponse`
        """
        return self._service_secret

    @service_secret.setter
    def service_secret(self, service_secret):
        r"""Sets the service_secret of this AdvancedConfigResponse.

        :param service_secret: The service_secret of this AdvancedConfigResponse.
        :type service_secret: :class:`huaweicloudsdkmodelarts.v1.ServiceSecretResponse`
        """
        self._service_secret = service_secret

    @property
    def dynamic_routing_enable(self):
        r"""Gets the dynamic_routing_enable of this AdvancedConfigResponse.

        **参数解释：** 智能路由开关。 **取值范围：** - TRUE：开启智能路由。 - FALSE：不开启智能路由。

        :return: The dynamic_routing_enable of this AdvancedConfigResponse.
        :rtype: bool
        """
        return self._dynamic_routing_enable

    @dynamic_routing_enable.setter
    def dynamic_routing_enable(self, dynamic_routing_enable):
        r"""Sets the dynamic_routing_enable of this AdvancedConfigResponse.

        **参数解释：** 智能路由开关。 **取值范围：** - TRUE：开启智能路由。 - FALSE：不开启智能路由。

        :param dynamic_routing_enable: The dynamic_routing_enable of this AdvancedConfigResponse.
        :type dynamic_routing_enable: bool
        """
        self._dynamic_routing_enable = dynamic_routing_enable

    @property
    def strategy(self):
        r"""Gets the strategy of this AdvancedConfigResponse.

        **参数解释：** 智能路由策略。 **取值范围：** - ROUND_ROBIN：轮询。 - ORIGIN_IP_HASH：源IP哈希。 - MIN_CONN：最小连接数。 - MIN_FIRST_TOKEN_TIME：最小首token时延。 - COMPOSITE：综合负载。 - SLO_BASED：SLO优先级。

        :return: The strategy of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._strategy

    @strategy.setter
    def strategy(self, strategy):
        r"""Sets the strategy of this AdvancedConfigResponse.

        **参数解释：** 智能路由策略。 **取值范围：** - ROUND_ROBIN：轮询。 - ORIGIN_IP_HASH：源IP哈希。 - MIN_CONN：最小连接数。 - MIN_FIRST_TOKEN_TIME：最小首token时延。 - COMPOSITE：综合负载。 - SLO_BASED：SLO优先级。

        :param strategy: The strategy of this AdvancedConfigResponse.
        :type strategy: str
        """
        self._strategy = strategy

    @property
    def metric_api_scheme(self):
        r"""Gets the metric_api_scheme of this AdvancedConfigResponse.

        **参数解释：** 指标接口服务请求协议。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。

        :return: The metric_api_scheme of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._metric_api_scheme

    @metric_api_scheme.setter
    def metric_api_scheme(self, metric_api_scheme):
        r"""Sets the metric_api_scheme of this AdvancedConfigResponse.

        **参数解释：** 指标接口服务请求协议。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。

        :param metric_api_scheme: The metric_api_scheme of this AdvancedConfigResponse.
        :type metric_api_scheme: str
        """
        self._metric_api_scheme = metric_api_scheme

    @property
    def metric_api_port(self):
        r"""Gets the metric_api_port of this AdvancedConfigResponse.

        **参数解释：** 指标接口端口号。 **取值范围：** [1, 65535]。

        :return: The metric_api_port of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._metric_api_port

    @metric_api_port.setter
    def metric_api_port(self, metric_api_port):
        r"""Sets the metric_api_port of this AdvancedConfigResponse.

        **参数解释：** 指标接口端口号。 **取值范围：** [1, 65535]。

        :param metric_api_port: The metric_api_port of this AdvancedConfigResponse.
        :type metric_api_port: str
        """
        self._metric_api_port = metric_api_port

    @property
    def metric_api_path(self):
        r"""Gets the metric_api_path of this AdvancedConfigResponse.

        **参数解释：** 指标接口path。 **取值范围：** 默认值metrics。

        :return: The metric_api_path of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._metric_api_path

    @metric_api_path.setter
    def metric_api_path(self, metric_api_path):
        r"""Sets the metric_api_path of this AdvancedConfigResponse.

        **参数解释：** 指标接口path。 **取值范围：** 默认值metrics。

        :param metric_api_path: The metric_api_path of this AdvancedConfigResponse.
        :type metric_api_path: str
        """
        self._metric_api_path = metric_api_path

    @property
    def ems_enable(self):
        r"""Gets the ems_enable of this AdvancedConfigResponse.

        **参数解释：** 是否开启EMS加速。 **取值范围：** - TRUE：开启EMS加速。 - FALSE：不开启EMS加速。

        :return: The ems_enable of this AdvancedConfigResponse.
        :rtype: bool
        """
        return self._ems_enable

    @ems_enable.setter
    def ems_enable(self, ems_enable):
        r"""Sets the ems_enable of this AdvancedConfigResponse.

        **参数解释：** 是否开启EMS加速。 **取值范围：** - TRUE：开启EMS加速。 - FALSE：不开启EMS加速。

        :param ems_enable: The ems_enable of this AdvancedConfigResponse.
        :type ems_enable: bool
        """
        self._ems_enable = ems_enable

    @property
    def custom_metrics_path(self):
        r"""Gets the custom_metrics_path of this AdvancedConfigResponse.

        **参数解释：** 自定义监控采集指标地址。

        :return: The custom_metrics_path of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._custom_metrics_path

    @custom_metrics_path.setter
    def custom_metrics_path(self, custom_metrics_path):
        r"""Sets the custom_metrics_path of this AdvancedConfigResponse.

        **参数解释：** 自定义监控采集指标地址。

        :param custom_metrics_path: The custom_metrics_path of this AdvancedConfigResponse.
        :type custom_metrics_path: str
        """
        self._custom_metrics_path = custom_metrics_path

    @property
    def mooncake_enable(self):
        r"""Gets the mooncake_enable of this AdvancedConfigResponse.

        **参数解释：** Mooncake缓存开关。 **约束限制：** 不涉及。 **取值范围：** - true：开启Mooncake缓存开关。 - false：关闭Mooncake缓存开关。 **默认取值：** false

        :return: The mooncake_enable of this AdvancedConfigResponse.
        :rtype: bool
        """
        return self._mooncake_enable

    @mooncake_enable.setter
    def mooncake_enable(self, mooncake_enable):
        r"""Sets the mooncake_enable of this AdvancedConfigResponse.

        **参数解释：** Mooncake缓存开关。 **约束限制：** 不涉及。 **取值范围：** - true：开启Mooncake缓存开关。 - false：关闭Mooncake缓存开关。 **默认取值：** false

        :param mooncake_enable: The mooncake_enable of this AdvancedConfigResponse.
        :type mooncake_enable: bool
        """
        self._mooncake_enable = mooncake_enable

    @property
    def port(self):
        r"""Gets the port of this AdvancedConfigResponse.

        **参数解释：** 容器端口号。 **取值范围：** [1, 65535]。

        :return: The port of this AdvancedConfigResponse.
        :rtype: int
        """
        return self._port

    @port.setter
    def port(self, port):
        r"""Sets the port of this AdvancedConfigResponse.

        **参数解释：** 容器端口号。 **取值范围：** [1, 65535]。

        :param port: The port of this AdvancedConfigResponse.
        :type port: int
        """
        self._port = port

    @property
    def protocol(self):
        r"""Gets the protocol of this AdvancedConfigResponse.

        **参数解释：** 服务请求协议。当选择WSS与WS时，服务接口会升级为WebSocket。开启WebSocket时，不支持同时设置“服务流量限制”。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。 - WSS：WebSocket Secure协议。 - WS：WebSocket协议。 - [TCP：传输控制协议。](tag:hws,hws_hk) - [NA：不使用任何协议。](tag:hws,hws_hk)

        :return: The protocol of this AdvancedConfigResponse.
        :rtype: str
        """
        return self._protocol

    @protocol.setter
    def protocol(self, protocol):
        r"""Sets the protocol of this AdvancedConfigResponse.

        **参数解释：** 服务请求协议。当选择WSS与WS时，服务接口会升级为WebSocket。开启WebSocket时，不支持同时设置“服务流量限制”。 **取值范围：** - HTTP：HTTP协议。 - HTTPS：HTTPS协议。 - WSS：WebSocket Secure协议。 - WS：WebSocket协议。 - [TCP：传输控制协议。](tag:hws,hws_hk) - [NA：不使用任何协议。](tag:hws,hws_hk)

        :param protocol: The protocol of this AdvancedConfigResponse.
        :type protocol: str
        """
        self._protocol = protocol

    @property
    def network_isolation_enable(self):
        r"""Gets the network_isolation_enable of this AdvancedConfigResponse.

        **参数解释：** 网络隔离开关。开启后，部署实例之间的网络流量将被隔离，提升安全性。 **约束限制：** - 专属资源池：可传 true 或 false，不传时默认 true。 - 公共资源池：强制 true，传入 false 将返回 400 错误。 **取值范围：** - true：开启网络隔离。 - false：关闭网络隔离。 **默认取值：** true

        :return: The network_isolation_enable of this AdvancedConfigResponse.
        :rtype: bool
        """
        return self._network_isolation_enable

    @network_isolation_enable.setter
    def network_isolation_enable(self, network_isolation_enable):
        r"""Sets the network_isolation_enable of this AdvancedConfigResponse.

        **参数解释：** 网络隔离开关。开启后，部署实例之间的网络流量将被隔离，提升安全性。 **约束限制：** - 专属资源池：可传 true 或 false，不传时默认 true。 - 公共资源池：强制 true，传入 false 将返回 400 错误。 **取值范围：** - true：开启网络隔离。 - false：关闭网络隔离。 **默认取值：** true

        :param network_isolation_enable: The network_isolation_enable of this AdvancedConfigResponse.
        :type network_isolation_enable: bool
        """
        self._network_isolation_enable = network_isolation_enable

    @property
    def ports(self):
        r"""Gets the ports of this AdvancedConfigResponse.

        **参数解释：** 额外端口列表。除主端口（port 字段）外的其他监听端口。 **约束限制：** - 专属资源池：最多配置 10 个额外端口，端口号不能与主端口重复。 - 公共资源池：不支持额外端口，传入非空值将返回 400 错误。 **默认取值：** 不涉及（为空表示无额外端口）。

        :return: The ports of this AdvancedConfigResponse.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        """
        return self._ports

    @ports.setter
    def ports(self, ports):
        r"""Sets the ports of this AdvancedConfigResponse.

        **参数解释：** 额外端口列表。除主端口（port 字段）外的其他监听端口。 **约束限制：** - 专属资源池：最多配置 10 个额外端口，端口号不能与主端口重复。 - 公共资源池：不支持额外端口，传入非空值将返回 400 错误。 **默认取值：** 不涉及（为空表示无额外端口）。

        :param ports: The ports of this AdvancedConfigResponse.
        :type ports: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        """
        self._ports = ports

    @property
    def internal_access(self):
        r"""Gets the internal_access of this AdvancedConfigResponse.

        :return: The internal_access of this AdvancedConfigResponse.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.InternalAccess`
        """
        return self._internal_access

    @internal_access.setter
    def internal_access(self, internal_access):
        r"""Sets the internal_access of this AdvancedConfigResponse.

        :param internal_access: The internal_access of this AdvancedConfigResponse.
        :type internal_access: :class:`huaweicloudsdkmodelarts.v1.InternalAccess`
        """
        self._internal_access = internal_access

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
        if not isinstance(other, AdvancedConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
