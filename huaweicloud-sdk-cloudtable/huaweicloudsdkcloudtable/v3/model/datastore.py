# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Datastore:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'version': 'str',
        'type': 'str'
    }

    attribute_map = {
        'version': 'version',
        'type': 'type'
    }

    def __init__(self, version=None, type=None):
        r"""Datastore

        The model defined in huaweicloud sdk

        :param version: **参数解释**：内核引擎版本号。 **约束限制**：必选，不允许空白；须为所选引擎在版本清单中可用的版本。 **取值范围**：长度 1-255 个字符，只允许字母、数字、点、下划线和连字符。 **默认取值**：不涉及。
        :type version: str
        :param type: **参数解释**：集群数据库类型。 **约束限制**：必选，不允许空白；决定 feature_map 与 cluster_instance_info 中可用的属性与角色。 **取值范围**：hbase、doris、clickhouse、starrocks。 **默认取值**：不涉及。
        :type type: str
        """
        
        

        self._version = None
        self._type = None
        self.discriminator = None

        self.version = version
        self.type = type

    @property
    def version(self):
        r"""Gets the version of this Datastore.

        **参数解释**：内核引擎版本号。 **约束限制**：必选，不允许空白；须为所选引擎在版本清单中可用的版本。 **取值范围**：长度 1-255 个字符，只允许字母、数字、点、下划线和连字符。 **默认取值**：不涉及。

        :return: The version of this Datastore.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this Datastore.

        **参数解释**：内核引擎版本号。 **约束限制**：必选，不允许空白；须为所选引擎在版本清单中可用的版本。 **取值范围**：长度 1-255 个字符，只允许字母、数字、点、下划线和连字符。 **默认取值**：不涉及。

        :param version: The version of this Datastore.
        :type version: str
        """
        self._version = version

    @property
    def type(self):
        r"""Gets the type of this Datastore.

        **参数解释**：集群数据库类型。 **约束限制**：必选，不允许空白；决定 feature_map 与 cluster_instance_info 中可用的属性与角色。 **取值范围**：hbase、doris、clickhouse、starrocks。 **默认取值**：不涉及。

        :return: The type of this Datastore.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this Datastore.

        **参数解释**：集群数据库类型。 **约束限制**：必选，不允许空白；决定 feature_map 与 cluster_instance_info 中可用的属性与角色。 **取值范围**：hbase、doris、clickhouse、starrocks。 **默认取值**：不涉及。

        :param type: The type of this Datastore.
        :type type: str
        """
        self._type = type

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
        if not isinstance(other, Datastore):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
