# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Extend:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'field': 'str',
        'cn': 'str',
        'des_cn': 'str',
        'en': 'str',
        'des_en': 'str',
        'unit': 'str'
    }

    attribute_map = {
        'field': 'field',
        'cn': 'cn',
        'des_cn': 'des_cn',
        'en': 'en',
        'des_en': 'des_en',
        'unit': 'unit'
    }

    def __init__(self, field=None, cn=None, des_cn=None, en=None, des_en=None, unit=None):
        r"""Extend

        The model defined in huaweicloud sdk

        :param field: **参数解释**：指标扩展字段。 **取值范围**：不涉及。
        :type field: str
        :param cn: **参数解释**：指标扩展字段中文名称。 **取值范围**：不涉及。
        :type cn: str
        :param des_cn: **参数解释**：指标扩展字段中文描述。 **取值范围**：不涉及。
        :type des_cn: str
        :param en: **参数解释**：指标扩展字段英文名称。 **取值范围**：不涉及。
        :type en: str
        :param des_en: **参数解释**：指标扩展字段英文描述。 **取值范围**：不涉及。
        :type des_en: str
        :param unit: **参数解释**：指标扩展字段单位。 **取值范围**：不涉及。
        :type unit: str
        """
        
        

        self._field = None
        self._cn = None
        self._des_cn = None
        self._en = None
        self._des_en = None
        self._unit = None
        self.discriminator = None

        if field is not None:
            self.field = field
        if cn is not None:
            self.cn = cn
        if des_cn is not None:
            self.des_cn = des_cn
        if en is not None:
            self.en = en
        if des_en is not None:
            self.des_en = des_en
        if unit is not None:
            self.unit = unit

    @property
    def field(self):
        r"""Gets the field of this Extend.

        **参数解释**：指标扩展字段。 **取值范围**：不涉及。

        :return: The field of this Extend.
        :rtype: str
        """
        return self._field

    @field.setter
    def field(self, field):
        r"""Sets the field of this Extend.

        **参数解释**：指标扩展字段。 **取值范围**：不涉及。

        :param field: The field of this Extend.
        :type field: str
        """
        self._field = field

    @property
    def cn(self):
        r"""Gets the cn of this Extend.

        **参数解释**：指标扩展字段中文名称。 **取值范围**：不涉及。

        :return: The cn of this Extend.
        :rtype: str
        """
        return self._cn

    @cn.setter
    def cn(self, cn):
        r"""Sets the cn of this Extend.

        **参数解释**：指标扩展字段中文名称。 **取值范围**：不涉及。

        :param cn: The cn of this Extend.
        :type cn: str
        """
        self._cn = cn

    @property
    def des_cn(self):
        r"""Gets the des_cn of this Extend.

        **参数解释**：指标扩展字段中文描述。 **取值范围**：不涉及。

        :return: The des_cn of this Extend.
        :rtype: str
        """
        return self._des_cn

    @des_cn.setter
    def des_cn(self, des_cn):
        r"""Sets the des_cn of this Extend.

        **参数解释**：指标扩展字段中文描述。 **取值范围**：不涉及。

        :param des_cn: The des_cn of this Extend.
        :type des_cn: str
        """
        self._des_cn = des_cn

    @property
    def en(self):
        r"""Gets the en of this Extend.

        **参数解释**：指标扩展字段英文名称。 **取值范围**：不涉及。

        :return: The en of this Extend.
        :rtype: str
        """
        return self._en

    @en.setter
    def en(self, en):
        r"""Sets the en of this Extend.

        **参数解释**：指标扩展字段英文名称。 **取值范围**：不涉及。

        :param en: The en of this Extend.
        :type en: str
        """
        self._en = en

    @property
    def des_en(self):
        r"""Gets the des_en of this Extend.

        **参数解释**：指标扩展字段英文描述。 **取值范围**：不涉及。

        :return: The des_en of this Extend.
        :rtype: str
        """
        return self._des_en

    @des_en.setter
    def des_en(self, des_en):
        r"""Sets the des_en of this Extend.

        **参数解释**：指标扩展字段英文描述。 **取值范围**：不涉及。

        :param des_en: The des_en of this Extend.
        :type des_en: str
        """
        self._des_en = des_en

    @property
    def unit(self):
        r"""Gets the unit of this Extend.

        **参数解释**：指标扩展字段单位。 **取值范围**：不涉及。

        :return: The unit of this Extend.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this Extend.

        **参数解释**：指标扩展字段单位。 **取值范围**：不涉及。

        :param unit: The unit of this Extend.
        :type unit: str
        """
        self._unit = unit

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
        if not isinstance(other, Extend):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
