# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListFlavorsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'x_language': 'str',
        'datastore_type': 'str',
        'datastore_version': 'str'
    }

    attribute_map = {
        'x_language': 'X-Language',
        'datastore_type': 'datastore_type',
        'datastore_version': 'datastore_version'
    }

    def __init__(self, x_language=None, datastore_type=None, datastore_version=None):
        r"""ListFlavorsRequest

        The model defined in huaweicloud sdk

        :param x_language: **参数解释**：语言类型。 **约束限制**：不涉及。 **取值范围**：zh-cn、en-us。 **默认取值**：en-us。
        :type x_language: str
        :param datastore_type: **参数解释**：引擎类型。 **约束限制**：可选。不传时返回全部引擎、全部版本的规格。 **取值范围**：hbase、doris、starrocks、clickhouse。 **默认取值**：不涉及。
        :type datastore_type: str
        :param datastore_version: **参数解释**：引擎版本号。 **约束限制**：可选。不传时返回该引擎全部版本下的规格。 **取值范围**：长度 1-64 个字符，取值来自规格查询响应中的 datastore.version。 **默认取值**：不涉及。
        :type datastore_version: str
        """
        
        

        self._x_language = None
        self._datastore_type = None
        self._datastore_version = None
        self.discriminator = None

        if x_language is not None:
            self.x_language = x_language
        if datastore_type is not None:
            self.datastore_type = datastore_type
        if datastore_version is not None:
            self.datastore_version = datastore_version

    @property
    def x_language(self):
        r"""Gets the x_language of this ListFlavorsRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及。 **取值范围**：zh-cn、en-us。 **默认取值**：en-us。

        :return: The x_language of this ListFlavorsRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this ListFlavorsRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及。 **取值范围**：zh-cn、en-us。 **默认取值**：en-us。

        :param x_language: The x_language of this ListFlavorsRequest.
        :type x_language: str
        """
        self._x_language = x_language

    @property
    def datastore_type(self):
        r"""Gets the datastore_type of this ListFlavorsRequest.

        **参数解释**：引擎类型。 **约束限制**：可选。不传时返回全部引擎、全部版本的规格。 **取值范围**：hbase、doris、starrocks、clickhouse。 **默认取值**：不涉及。

        :return: The datastore_type of this ListFlavorsRequest.
        :rtype: str
        """
        return self._datastore_type

    @datastore_type.setter
    def datastore_type(self, datastore_type):
        r"""Sets the datastore_type of this ListFlavorsRequest.

        **参数解释**：引擎类型。 **约束限制**：可选。不传时返回全部引擎、全部版本的规格。 **取值范围**：hbase、doris、starrocks、clickhouse。 **默认取值**：不涉及。

        :param datastore_type: The datastore_type of this ListFlavorsRequest.
        :type datastore_type: str
        """
        self._datastore_type = datastore_type

    @property
    def datastore_version(self):
        r"""Gets the datastore_version of this ListFlavorsRequest.

        **参数解释**：引擎版本号。 **约束限制**：可选。不传时返回该引擎全部版本下的规格。 **取值范围**：长度 1-64 个字符，取值来自规格查询响应中的 datastore.version。 **默认取值**：不涉及。

        :return: The datastore_version of this ListFlavorsRequest.
        :rtype: str
        """
        return self._datastore_version

    @datastore_version.setter
    def datastore_version(self, datastore_version):
        r"""Sets the datastore_version of this ListFlavorsRequest.

        **参数解释**：引擎版本号。 **约束限制**：可选。不传时返回该引擎全部版本下的规格。 **取值范围**：长度 1-64 个字符，取值来自规格查询响应中的 datastore.version。 **默认取值**：不涉及。

        :param datastore_version: The datastore_version of this ListFlavorsRequest.
        :type datastore_version: str
        """
        self._datastore_version = datastore_version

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
        if not isinstance(other, ListFlavorsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
