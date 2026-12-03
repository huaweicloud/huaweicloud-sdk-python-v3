# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreSpaceImportJobRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'format': 'str',
        'bucket': 'str',
        'file_path': 'str',
        'agency_name': 'str'
    }

    attribute_map = {
        'format': 'format',
        'bucket': 'bucket',
        'file_path': 'file_path',
        'agency_name': 'agency_name'
    }

    def __init__(self, format=None, bucket=None, file_path=None, agency_name=None):
        r"""CreateCoreSpaceImportJobRequestBody

        The model defined in huaweicloud sdk

        :param format: **参数解释：** 导入来源格式，当前仅支持 jsonl（AgentArts-Memory 平台导出的 JSONL 格式），默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: AgentArts-Memory JSONL 格式。 **默认取值：** jsonl。 
        :type format: str
        :param bucket: **参数解释：** 用户自建的 OBS 桶名，导入文件从此桶中读取。 **约束限制：** 需符合 OBS 桶命名规范。用户需先在 OBS 页面上传待导入的文件到此桶。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 
        :type bucket: str
        :param file_path: **参数解释：** 导入文件在桶中的完整文件路径（file_path）。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** 不涉及。 
        :type file_path: str
        :param agency_name: **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 
        :type agency_name: str
        """
        
        

        self._format = None
        self._bucket = None
        self._file_path = None
        self._agency_name = None
        self.discriminator = None

        if format is not None:
            self.format = format
        self.bucket = bucket
        self.file_path = file_path
        self.agency_name = agency_name

    @property
    def format(self):
        r"""Gets the format of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 导入来源格式，当前仅支持 jsonl（AgentArts-Memory 平台导出的 JSONL 格式），默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: AgentArts-Memory JSONL 格式。 **默认取值：** jsonl。 

        :return: The format of this CreateCoreSpaceImportJobRequestBody.
        :rtype: str
        """
        return self._format

    @format.setter
    def format(self, format):
        r"""Sets the format of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 导入来源格式，当前仅支持 jsonl（AgentArts-Memory 平台导出的 JSONL 格式），默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: AgentArts-Memory JSONL 格式。 **默认取值：** jsonl。 

        :param format: The format of this CreateCoreSpaceImportJobRequestBody.
        :type format: str
        """
        self._format = format

    @property
    def bucket(self):
        r"""Gets the bucket of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 用户自建的 OBS 桶名，导入文件从此桶中读取。 **约束限制：** 需符合 OBS 桶命名规范。用户需先在 OBS 页面上传待导入的文件到此桶。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 

        :return: The bucket of this CreateCoreSpaceImportJobRequestBody.
        :rtype: str
        """
        return self._bucket

    @bucket.setter
    def bucket(self, bucket):
        r"""Sets the bucket of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 用户自建的 OBS 桶名，导入文件从此桶中读取。 **约束限制：** 需符合 OBS 桶命名规范。用户需先在 OBS 页面上传待导入的文件到此桶。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 

        :param bucket: The bucket of this CreateCoreSpaceImportJobRequestBody.
        :type bucket: str
        """
        self._bucket = bucket

    @property
    def file_path(self):
        r"""Gets the file_path of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 导入文件在桶中的完整文件路径（file_path）。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** 不涉及。 

        :return: The file_path of this CreateCoreSpaceImportJobRequestBody.
        :rtype: str
        """
        return self._file_path

    @file_path.setter
    def file_path(self, file_path):
        r"""Sets the file_path of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** 导入文件在桶中的完整文件路径（file_path）。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** 不涉及。 

        :param file_path: The file_path of this CreateCoreSpaceImportJobRequestBody.
        :type file_path: str
        """
        self._file_path = file_path

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 

        :return: The agency_name of this CreateCoreSpaceImportJobRequestBody.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CreateCoreSpaceImportJobRequestBody.

        **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 

        :param agency_name: The agency_name of this CreateCoreSpaceImportJobRequestBody.
        :type agency_name: str
        """
        self._agency_name = agency_name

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
        if not isinstance(other, CreateCoreSpaceImportJobRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
