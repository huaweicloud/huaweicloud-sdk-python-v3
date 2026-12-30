# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RestartInstanceRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_name': 'str'
    }

    attribute_map = {
        'instance_name': 'instance_name'
    }

    def __init__(self, instance_name=None):
        r"""RestartInstanceRequestBody

        The model defined in huaweicloud sdk

        :param instance_name: **参数解释**：要重启的实例名称，取自[查询集群实例列表](x-wc://file&#x3D;zh-cn_topic_0000002809760208.html)接口返回的instance_name。 **约束限制**：取值需与集群内实例名称后缀一致，匹配不到或集群存在其他操作时拒绝。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符，例如regionserver-2-1。 **默认取值**：不涉及
        :type instance_name: str
        """
        
        

        self._instance_name = None
        self.discriminator = None

        self.instance_name = instance_name

    @property
    def instance_name(self):
        r"""Gets the instance_name of this RestartInstanceRequestBody.

        **参数解释**：要重启的实例名称，取自[查询集群实例列表](x-wc://file=zh-cn_topic_0000002809760208.html)接口返回的instance_name。 **约束限制**：取值需与集群内实例名称后缀一致，匹配不到或集群存在其他操作时拒绝。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符，例如regionserver-2-1。 **默认取值**：不涉及

        :return: The instance_name of this RestartInstanceRequestBody.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this RestartInstanceRequestBody.

        **参数解释**：要重启的实例名称，取自[查询集群实例列表](x-wc://file=zh-cn_topic_0000002809760208.html)接口返回的instance_name。 **约束限制**：取值需与集群内实例名称后缀一致，匹配不到或集群存在其他操作时拒绝。 **取值范围**：只能由英文字母、数字及“-”组成，且长度为1-64个字符，例如regionserver-2-1。 **默认取值**：不涉及

        :param instance_name: The instance_name of this RestartInstanceRequestBody.
        :type instance_name: str
        """
        self._instance_name = instance_name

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
        if not isinstance(other, RestartInstanceRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
