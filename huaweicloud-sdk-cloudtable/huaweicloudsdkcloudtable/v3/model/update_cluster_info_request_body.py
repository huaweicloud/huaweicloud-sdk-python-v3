# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateClusterInfoRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'sg_id_list': 'list[str]',
        'cluster_alias': 'str'
    }

    attribute_map = {
        'sg_id_list': 'sg_id_list',
        'cluster_alias': 'cluster_alias'
    }

    def __init__(self, sg_id_list=None, cluster_alias=None):
        r"""UpdateClusterInfoRequestBody

        The model defined in huaweicloud sdk

        :param sg_id_list: **参数解释**：安全组ID列表。 **约束限制**：可选，修改集群信息时用于替换集群绑定的安全组。 **取值范围**：数组元素个数 0-5，每个元素为安全组ID字符串。 **默认取值**：不涉及，未传则不修改安全组。
        :type sg_id_list: list[str]
        :param cluster_alias: **参数解释**：集群别名。 **约束限制**：可选，用于替换集群展示名。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符。 **默认取值**：不涉及。
        :type cluster_alias: str
        """
        
        

        self._sg_id_list = None
        self._cluster_alias = None
        self.discriminator = None

        if sg_id_list is not None:
            self.sg_id_list = sg_id_list
        if cluster_alias is not None:
            self.cluster_alias = cluster_alias

    @property
    def sg_id_list(self):
        r"""Gets the sg_id_list of this UpdateClusterInfoRequestBody.

        **参数解释**：安全组ID列表。 **约束限制**：可选，修改集群信息时用于替换集群绑定的安全组。 **取值范围**：数组元素个数 0-5，每个元素为安全组ID字符串。 **默认取值**：不涉及，未传则不修改安全组。

        :return: The sg_id_list of this UpdateClusterInfoRequestBody.
        :rtype: list[str]
        """
        return self._sg_id_list

    @sg_id_list.setter
    def sg_id_list(self, sg_id_list):
        r"""Sets the sg_id_list of this UpdateClusterInfoRequestBody.

        **参数解释**：安全组ID列表。 **约束限制**：可选，修改集群信息时用于替换集群绑定的安全组。 **取值范围**：数组元素个数 0-5，每个元素为安全组ID字符串。 **默认取值**：不涉及，未传则不修改安全组。

        :param sg_id_list: The sg_id_list of this UpdateClusterInfoRequestBody.
        :type sg_id_list: list[str]
        """
        self._sg_id_list = sg_id_list

    @property
    def cluster_alias(self):
        r"""Gets the cluster_alias of this UpdateClusterInfoRequestBody.

        **参数解释**：集群别名。 **约束限制**：可选，用于替换集群展示名。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符。 **默认取值**：不涉及。

        :return: The cluster_alias of this UpdateClusterInfoRequestBody.
        :rtype: str
        """
        return self._cluster_alias

    @cluster_alias.setter
    def cluster_alias(self, cluster_alias):
        r"""Sets the cluster_alias of this UpdateClusterInfoRequestBody.

        **参数解释**：集群别名。 **约束限制**：可选，用于替换集群展示名。 **取值范围**：长度 4-32 个字符，以字母开头，只允许字母、数字与连字符。 **默认取值**：不涉及。

        :param cluster_alias: The cluster_alias of this UpdateClusterInfoRequestBody.
        :type cluster_alias: str
        """
        self._cluster_alias = cluster_alias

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
        if not isinstance(other, UpdateClusterInfoRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
