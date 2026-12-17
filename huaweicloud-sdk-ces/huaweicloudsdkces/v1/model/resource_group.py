# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceGroup:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'namespace': 'str',
        'dimensions': 'list[MetricsDimensionResp]',
        'status': 'str',
        'event_type': 'int',
        'name': 'str',
        'product_name': 'str',
        'resource_level': 'str'
    }

    attribute_map = {
        'namespace': 'namespace',
        'dimensions': 'dimensions',
        'status': 'status',
        'event_type': 'event_type',
        'name': 'name',
        'product_name': 'product_name',
        'resource_level': 'resource_level'
    }

    def __init__(self, namespace=None, dimensions=None, status=None, event_type=None, name=None, product_name=None, resource_level=None):
        r"""ResourceGroup

        The model defined in huaweicloud sdk

        :param namespace: **参数解释**： 资源类型。即命名空间，如弹性云服务器的资源命名空间为：SYS.ECS；各服务命名空间请参阅[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）；service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_。
        :type namespace: str
        :param dimensions: **参数解释**： 资源的维度信息
        :type dimensions: list[:class:`huaweicloudsdkces.v1.MetricsDimensionResp`]
        :param status: **参数解释**： 资源健康状态。 **取值范围**： - health: 表示无告警 - unhealth: 表示告警中 - no_alarm_rule: 表示未设置告警规则
        :type status: str
        :param event_type: **参数解释**： 事件类型。该参数已废弃，不再使用，请忽略该字段。
        :type event_type: int
        :param name: **参数解释**： 资源名称。已废弃。
        :type name: str
        :param product_name: **参数解释**： 云产品名称。已废弃。
        :type product_name: str
        :param resource_level: **参数解释**： 资源层级。已废弃。
        :type resource_level: str
        """
        
        

        self._namespace = None
        self._dimensions = None
        self._status = None
        self._event_type = None
        self._name = None
        self._product_name = None
        self._resource_level = None
        self.discriminator = None

        if namespace is not None:
            self.namespace = namespace
        if dimensions is not None:
            self.dimensions = dimensions
        if status is not None:
            self.status = status
        if event_type is not None:
            self.event_type = event_type
        if name is not None:
            self.name = name
        if product_name is not None:
            self.product_name = product_name
        if resource_level is not None:
            self.resource_level = resource_level

    @property
    def namespace(self):
        r"""Gets the namespace of this ResourceGroup.

        **参数解释**： 资源类型。即命名空间，如弹性云服务器的资源命名空间为：SYS.ECS；各服务命名空间请参阅[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）；service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_。

        :return: The namespace of this ResourceGroup.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this ResourceGroup.

        **参数解释**： 资源类型。即命名空间，如弹性云服务器的资源命名空间为：SYS.ECS；各服务命名空间请参阅[[支持监控的服务列表](https://support.huaweicloud.com/api-ces/ces_03_0059.html)](tag:hc)[[支持监控的服务列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0059.html)](tag:hk)[[支持监控的服务列表](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0059.html)](tag:hws_eu)[[支持监控的服务列表](ces_03_0059.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。 **取值范围**： 格式为service.item，如SYS.ECS（弹性云服务器）；service和item必须是字符串，必须以字母开头，只能包含0-9/a-z/A-Z/_。

        :param namespace: The namespace of this ResourceGroup.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def dimensions(self):
        r"""Gets the dimensions of this ResourceGroup.

        **参数解释**： 资源的维度信息

        :return: The dimensions of this ResourceGroup.
        :rtype: list[:class:`huaweicloudsdkces.v1.MetricsDimensionResp`]
        """
        return self._dimensions

    @dimensions.setter
    def dimensions(self, dimensions):
        r"""Sets the dimensions of this ResourceGroup.

        **参数解释**： 资源的维度信息

        :param dimensions: The dimensions of this ResourceGroup.
        :type dimensions: list[:class:`huaweicloudsdkces.v1.MetricsDimensionResp`]
        """
        self._dimensions = dimensions

    @property
    def status(self):
        r"""Gets the status of this ResourceGroup.

        **参数解释**： 资源健康状态。 **取值范围**： - health: 表示无告警 - unhealth: 表示告警中 - no_alarm_rule: 表示未设置告警规则

        :return: The status of this ResourceGroup.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ResourceGroup.

        **参数解释**： 资源健康状态。 **取值范围**： - health: 表示无告警 - unhealth: 表示告警中 - no_alarm_rule: 表示未设置告警规则

        :param status: The status of this ResourceGroup.
        :type status: str
        """
        self._status = status

    @property
    def event_type(self):
        r"""Gets the event_type of this ResourceGroup.

        **参数解释**： 事件类型。该参数已废弃，不再使用，请忽略该字段。

        :return: The event_type of this ResourceGroup.
        :rtype: int
        """
        return self._event_type

    @event_type.setter
    def event_type(self, event_type):
        r"""Sets the event_type of this ResourceGroup.

        **参数解释**： 事件类型。该参数已废弃，不再使用，请忽略该字段。

        :param event_type: The event_type of this ResourceGroup.
        :type event_type: int
        """
        self._event_type = event_type

    @property
    def name(self):
        r"""Gets the name of this ResourceGroup.

        **参数解释**： 资源名称。已废弃。

        :return: The name of this ResourceGroup.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ResourceGroup.

        **参数解释**： 资源名称。已废弃。

        :param name: The name of this ResourceGroup.
        :type name: str
        """
        self._name = name

    @property
    def product_name(self):
        r"""Gets the product_name of this ResourceGroup.

        **参数解释**： 云产品名称。已废弃。

        :return: The product_name of this ResourceGroup.
        :rtype: str
        """
        return self._product_name

    @product_name.setter
    def product_name(self, product_name):
        r"""Sets the product_name of this ResourceGroup.

        **参数解释**： 云产品名称。已废弃。

        :param product_name: The product_name of this ResourceGroup.
        :type product_name: str
        """
        self._product_name = product_name

    @property
    def resource_level(self):
        r"""Gets the resource_level of this ResourceGroup.

        **参数解释**： 资源层级。已废弃。

        :return: The resource_level of this ResourceGroup.
        :rtype: str
        """
        return self._resource_level

    @resource_level.setter
    def resource_level(self, resource_level):
        r"""Sets the resource_level of this ResourceGroup.

        **参数解释**： 资源层级。已废弃。

        :param resource_level: The resource_level of this ResourceGroup.
        :type resource_level: str
        """
        self._resource_level = resource_level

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
        if not isinstance(other, ResourceGroup):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
