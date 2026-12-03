# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreIngressNetworkRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'subnet_id': 'str',
        'vpc_id': 'str'
    }

    attribute_map = {
        'subnet_id': 'subnet_id',
        'vpc_id': 'vpc_id'
    }

    def __init__(self, subnet_id=None, vpc_id=None):
        r"""CreateCoreIngressNetworkRequestBody

        The model defined in huaweicloud sdk

        :param subnet_id: **参数解释**： VPC子网ID。
        :type subnet_id: str
        :param vpc_id: **参数解释**: VPC ID，可以通过VPC的控制台页面或者VPC查询接口获取。建议使用时配置该参数，如果该参数未配置则通过subnet_id进行间接查询获取对应的VPC ID。 **约束限制**: 不涉及。 **取值范围**: 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值**: 不涉及。
        :type vpc_id: str
        """
        
        

        self._subnet_id = None
        self._vpc_id = None
        self.discriminator = None

        self.subnet_id = subnet_id
        if vpc_id is not None:
            self.vpc_id = vpc_id

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this CreateCoreIngressNetworkRequestBody.

        **参数解释**： VPC子网ID。

        :return: The subnet_id of this CreateCoreIngressNetworkRequestBody.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this CreateCoreIngressNetworkRequestBody.

        **参数解释**： VPC子网ID。

        :param subnet_id: The subnet_id of this CreateCoreIngressNetworkRequestBody.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this CreateCoreIngressNetworkRequestBody.

        **参数解释**: VPC ID，可以通过VPC的控制台页面或者VPC查询接口获取。建议使用时配置该参数，如果该参数未配置则通过subnet_id进行间接查询获取对应的VPC ID。 **约束限制**: 不涉及。 **取值范围**: 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值**: 不涉及。

        :return: The vpc_id of this CreateCoreIngressNetworkRequestBody.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this CreateCoreIngressNetworkRequestBody.

        **参数解释**: VPC ID，可以通过VPC的控制台页面或者VPC查询接口获取。建议使用时配置该参数，如果该参数未配置则通过subnet_id进行间接查询获取对应的VPC ID。 **约束限制**: 不涉及。 **取值范围**: 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值**: 不涉及。

        :param vpc_id: The vpc_id of this CreateCoreIngressNetworkRequestBody.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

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
        if not isinstance(other, CreateCoreIngressNetworkRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
