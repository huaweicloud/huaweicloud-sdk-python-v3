# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class GetResourceGroupResources:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'status': 'str',
        'event_status': 'str',
        'dimensions': 'list[ResourceDimension]',
        'extend_relation_id': 'str',
        'tags': 'str',
        'resource_name': 'str',
        'product_name': 'str',
        'resource_level': 'ResourceLevelResp',
        'enterprise_project_id': 'str'
    }

    attribute_map = {
        'status': 'status',
        'event_status': 'event_status',
        'dimensions': 'dimensions',
        'extend_relation_id': 'extend_relation_id',
        'tags': 'tags',
        'resource_name': 'resource_name',
        'product_name': 'product_name',
        'resource_level': 'resource_level',
        'enterprise_project_id': 'enterprise_project_id'
    }

    def __init__(self, status=None, event_status=None, dimensions=None, extend_relation_id=None, tags=None, resource_name=None, product_name=None, resource_level=None, enterprise_project_id=None):
        r"""GetResourceGroupResources

        The model defined in huaweicloud sdk

        :param status: **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 
        :type status: str
        :param event_status: **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 
        :type event_status: str
        :param dimensions: 资源的维度信息
        :type dimensions: list[:class:`huaweicloudsdkces.v2.ResourceDimension`]
        :param extend_relation_id: **参数解释**： 企业项目ID。如何查询企业项目ID，请参考[[获取企业项目ID](https://support.huaweicloud.com/api-ces/ces_03_0061.html)](tag:hc)[[获取企业项目ID](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0061.html)](tag:hk)[[获取企业项目ID](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0061.html)](tag:hws_eu)[[获取企业项目ID](ces_03_0061.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。     **取值范围**： 只能包含小写字母、数字、“-”。0 代表默认企业项目ID。 
        :type extend_relation_id: str
        :param tags: **参数解释**： 资源的tag信息,格式为key/value的json字符串,样例为\&quot;{\\\&quot;sss\\\&quot;:\\\&quot;aaa\\\&quot;}\&quot;。 **取值范围**： 字符串长度0到10240。 
        :type tags: str
        :param resource_name: **参数解释**： 资源名称。 **取值范围**： 长度0到128个字符。 
        :type resource_name: str
        :param product_name: **参数解释**： 当资源层级为云产品时的云产品名称，一般由\&quot;服务命名空间，服务首层维度名称\&quot;组成，如\&quot;SYS.ECS,instance_id\&quot;。 **取值范围**： 长度为0到128个字符。 
        :type product_name: str
        :param resource_level: 
        :type resource_level: :class:`huaweicloudsdkces.v2.ResourceLevelResp`
        :param enterprise_project_id: **参数解释**： 此字段**已废弃**。企业项目ID，值固定为空。 **取值范围**： 由数字、字母和-组成，字符串长度范围1到128。 
        :type enterprise_project_id: str
        """
        
        

        self._status = None
        self._event_status = None
        self._dimensions = None
        self._extend_relation_id = None
        self._tags = None
        self._resource_name = None
        self._product_name = None
        self._resource_level = None
        self._enterprise_project_id = None
        self.discriminator = None

        self.status = status
        if event_status is not None:
            self.event_status = event_status
        self.dimensions = dimensions
        if extend_relation_id is not None:
            self.extend_relation_id = extend_relation_id
        if tags is not None:
            self.tags = tags
        if resource_name is not None:
            self.resource_name = resource_name
        if product_name is not None:
            self.product_name = product_name
        if resource_level is not None:
            self.resource_level = resource_level
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id

    @property
    def status(self):
        r"""Gets the status of this GetResourceGroupResources.

        **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 

        :return: The status of this GetResourceGroupResources.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this GetResourceGroupResources.

        **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 

        :param status: The status of this GetResourceGroupResources.
        :type status: str
        """
        self._status = status

    @property
    def event_status(self):
        r"""Gets the event_status of this GetResourceGroupResources.

        **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 

        :return: The event_status of this GetResourceGroupResources.
        :rtype: str
        """
        return self._event_status

    @event_status.setter
    def event_status(self, event_status):
        r"""Sets the event_status of this GetResourceGroupResources.

        **参数解释**： 按事件告警状态信息进行过滤。 **取值范围**： - health: 表示无告警。 - unhealthy: 表示告警中。 - no_alarm_rule: 表示未设置告警规则。 

        :param event_status: The event_status of this GetResourceGroupResources.
        :type event_status: str
        """
        self._event_status = event_status

    @property
    def dimensions(self):
        r"""Gets the dimensions of this GetResourceGroupResources.

        资源的维度信息

        :return: The dimensions of this GetResourceGroupResources.
        :rtype: list[:class:`huaweicloudsdkces.v2.ResourceDimension`]
        """
        return self._dimensions

    @dimensions.setter
    def dimensions(self, dimensions):
        r"""Sets the dimensions of this GetResourceGroupResources.

        资源的维度信息

        :param dimensions: The dimensions of this GetResourceGroupResources.
        :type dimensions: list[:class:`huaweicloudsdkces.v2.ResourceDimension`]
        """
        self._dimensions = dimensions

    @property
    def extend_relation_id(self):
        r"""Gets the extend_relation_id of this GetResourceGroupResources.

        **参数解释**： 企业项目ID。如何查询企业项目ID，请参考[[获取企业项目ID](https://support.huaweicloud.com/api-ces/ces_03_0061.html)](tag:hc)[[获取企业项目ID](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0061.html)](tag:hk)[[获取企业项目ID](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0061.html)](tag:hws_eu)[[获取企业项目ID](ces_03_0061.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。     **取值范围**： 只能包含小写字母、数字、“-”。0 代表默认企业项目ID。 

        :return: The extend_relation_id of this GetResourceGroupResources.
        :rtype: str
        """
        return self._extend_relation_id

    @extend_relation_id.setter
    def extend_relation_id(self, extend_relation_id):
        r"""Sets the extend_relation_id of this GetResourceGroupResources.

        **参数解释**： 企业项目ID。如何查询企业项目ID，请参考[[获取企业项目ID](https://support.huaweicloud.com/api-ces/ces_03_0061.html)](tag:hc)[[获取企业项目ID](https://support.huaweicloud.com/intl/zh-cn/api-ces/ces_03_0061.html)](tag:hk)[[获取企业项目ID](https://support.huaweicloud.com/eu/en-us/api-ces/ces_03_0061.html)](tag:hws_eu)[[获取企业项目ID](ces_03_0061.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)。     **取值范围**： 只能包含小写字母、数字、“-”。0 代表默认企业项目ID。 

        :param extend_relation_id: The extend_relation_id of this GetResourceGroupResources.
        :type extend_relation_id: str
        """
        self._extend_relation_id = extend_relation_id

    @property
    def tags(self):
        r"""Gets the tags of this GetResourceGroupResources.

        **参数解释**： 资源的tag信息,格式为key/value的json字符串,样例为\"{\\\"sss\\\":\\\"aaa\\\"}\"。 **取值范围**： 字符串长度0到10240。 

        :return: The tags of this GetResourceGroupResources.
        :rtype: str
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this GetResourceGroupResources.

        **参数解释**： 资源的tag信息,格式为key/value的json字符串,样例为\"{\\\"sss\\\":\\\"aaa\\\"}\"。 **取值范围**： 字符串长度0到10240。 

        :param tags: The tags of this GetResourceGroupResources.
        :type tags: str
        """
        self._tags = tags

    @property
    def resource_name(self):
        r"""Gets the resource_name of this GetResourceGroupResources.

        **参数解释**： 资源名称。 **取值范围**： 长度0到128个字符。 

        :return: The resource_name of this GetResourceGroupResources.
        :rtype: str
        """
        return self._resource_name

    @resource_name.setter
    def resource_name(self, resource_name):
        r"""Sets the resource_name of this GetResourceGroupResources.

        **参数解释**： 资源名称。 **取值范围**： 长度0到128个字符。 

        :param resource_name: The resource_name of this GetResourceGroupResources.
        :type resource_name: str
        """
        self._resource_name = resource_name

    @property
    def product_name(self):
        r"""Gets the product_name of this GetResourceGroupResources.

        **参数解释**： 当资源层级为云产品时的云产品名称，一般由\"服务命名空间，服务首层维度名称\"组成，如\"SYS.ECS,instance_id\"。 **取值范围**： 长度为0到128个字符。 

        :return: The product_name of this GetResourceGroupResources.
        :rtype: str
        """
        return self._product_name

    @product_name.setter
    def product_name(self, product_name):
        r"""Sets the product_name of this GetResourceGroupResources.

        **参数解释**： 当资源层级为云产品时的云产品名称，一般由\"服务命名空间，服务首层维度名称\"组成，如\"SYS.ECS,instance_id\"。 **取值范围**： 长度为0到128个字符。 

        :param product_name: The product_name of this GetResourceGroupResources.
        :type product_name: str
        """
        self._product_name = product_name

    @property
    def resource_level(self):
        r"""Gets the resource_level of this GetResourceGroupResources.

        :return: The resource_level of this GetResourceGroupResources.
        :rtype: :class:`huaweicloudsdkces.v2.ResourceLevelResp`
        """
        return self._resource_level

    @resource_level.setter
    def resource_level(self, resource_level):
        r"""Sets the resource_level of this GetResourceGroupResources.

        :param resource_level: The resource_level of this GetResourceGroupResources.
        :type resource_level: :class:`huaweicloudsdkces.v2.ResourceLevelResp`
        """
        self._resource_level = resource_level

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this GetResourceGroupResources.

        **参数解释**： 此字段**已废弃**。企业项目ID，值固定为空。 **取值范围**： 由数字、字母和-组成，字符串长度范围1到128。 

        :return: The enterprise_project_id of this GetResourceGroupResources.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this GetResourceGroupResources.

        **参数解释**： 此字段**已废弃**。企业项目ID，值固定为空。 **取值范围**： 由数字、字母和-组成，字符串长度范围1到128。 

        :param enterprise_project_id: The enterprise_project_id of this GetResourceGroupResources.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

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
        if not isinstance(other, GetResourceGroupResources):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
